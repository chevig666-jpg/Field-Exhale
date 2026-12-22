"""C0 start-time gate. The 16 shards emit independent, atomic transfer rows."""
import argparse
import json
import math
import os
import platform
import sys
import time
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from functools import lru_cache
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import cumulative_trapezoid

from c_linear_sync import Layout, solve_k, source_profile
from c_project_pp import project_delta_phi, limber_delta_phi
from c_validate import (EARLY, FROZEN, GRIDS, background, grid, load_bg,
                        CHECK_L, cases, fingerprint, read_row, row_id)


def constraints(k, b, N, profile, state):
    """Synchronous-coordinate diagnostic only, never used for normalization."""
    a, hc = profile["a"], profile["Hc"]
    phi, psi = profile["Phi"], profile["Psi"]
    alpha = cumulative_trapezoid(a*psi/hc, N, initial=0.) / a
    eta_s = phi + hc*alpha
    # Finite differencing is independent of the momentum equation.
    h_prime = 2*k*k*alpha - 6*hc*np.gradient(eta_s, N, edge_order=2)
    rc = b.rc(N)
    rb, rg, rn = 3*b.Ob/a**3, 3*b.Og/a**4, 3*b.Onu/a**4
    s = state
    pi = rg*s["Pg"] + rn*s["Pr"]
    slip = 2*eta_s - 2*hc*alpha - a*a*pi/k**2 - (phi+psi)
    e2, x = (hc/a)**2, b.x(N)
    drho = (rc*s["Dc"] + rb*s["Db"] + rg*s["Dg"] + rn*s["Dr"]
            + e2*x*(np.sqrt(6)*s["chip"] - 6*x*psi) + b.dV(N)*s["chi"])
    drho_s = drho + 3*hc*alpha*(rc+rb+4*(rg+rn)/3+6*e2*x*x)
    terms = np.stack((k*k*eta_s, -hc*h_prime/2, a*a*drho_s/2))
    return dict(slip_abs=float(np.max(abs(slip))),
                constraint_peak_ratio=float(abs(terms.sum(0)).max()/np.abs(terms).sum(0).max()))


@lru_cache(maxsize=4)
def cached_background(dc, early):
    return load_bg(dc, early)


def compute(case):
    dc, kind, i, start = case
    b = cached_background(dc, start == 7)
    km = float(grid(kind)[i])
    k = km / b.H0_mpc()
    tail = kind == "tail"
    eta = float(b.eta(-math.log(1092))) / b.H0_mpc()
    hierarchy = max(200, math.ceil(1.3*km*eta)) if tail else 200
    method = "Radau" if tail else "LSODA"
    size = 80000 if tail else 10000
    stats = {}
    t0 = time.monotonic()
    N, Y, _ = solve_k(k, b, lmax=hierarchy, method_full=method,
                      a_start=10.**(-start), stats=stats)
    layout = Layout(hierarchy)
    s = source_profile(k, Y, b, N, layout)
    diag = constraints(k, b, N, s, layout.unpack(Y))
    ls = np.arange(2, 2509)
    args = s["chi"], s["phi_w"]
    ph = project_delta_phi(*args, ls, k, b.chi_rec, n_uniform=size)
    selected = CHECK_L
    direct = project_delta_phi(*args, selected, k, b.chi_rec, n_uniform=size,
                               method="direct") if start == 6 else np.empty(0)
    limber = limber_delta_phi(*args, selected[-5:], k, b.chi_rec)
    if not all(np.isfinite(v).all() for v in (ph, direct, limber)) or not ph.any():
        raise ValueError(f"{case}: invalid projection")
    meta = dict(case=case, k_mpc=km, k_eta_start=k*float(b.eta(N[0])),
                bg=(EARLY if start == 7 else FROZEN)[dc], grid=GRIDS[kind][1],
                method=method, lmax=hierarchy, n_uniform=size,
                elapsed_sec=time.monotonic()-t0, stats=stats, diagnostics=diag)
    return ph, direct, limber, meta


def atomic(path, write):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as stream:
        write(stream)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(tmp, path)


def shard(out, number, workers):
    out.mkdir(exist_ok=True, parents=True)
    identity = fingerprint()
    plan = cases()[number::16]
    status = out / f"shard-{number:02d}.json"
    record = dict(shard=number, expected_points=len(plan), completed_points=0,
                  configuration=identity, python=sys.version, numpy=np.__version__,
                  scipy=scipy.__version__, machine=platform.machine(),
                  commit=os.getenv("GITHUB_SHA"), run=os.getenv("GITHUB_RUN_ID"),
                  attempt=os.getenv("GITHUB_RUN_ATTEMPT"), rows={})

    def snapshot(state):
        record.update(status=state, completed_points=len(record["rows"]))
        data = json.dumps(record, sort_keys=True, allow_nan=False, indent=1).encode()
        atomic(status, lambda f: f.write(data))
        if json.loads(status.read_text()) != record:
            raise RuntimeError("snapshot readback failed")

    try:
        record["background"] = background()
        pending = []
        for case in plan:
            path = out / (row_id(case)+".npz")
            if path.exists():
                _, _, meta = read_row(path, case, identity)
                record["rows"][path.name] = meta
            else:
                pending.append(case)
        snapshot("partial")
        with ProcessPoolExecutor(max_workers=workers) as pool:
            running = {}
            while pending or running:
                while pending and len(running) < workers:
                    case = pending.pop(0)
                    running[pool.submit(compute, case)] = case
                ready, _ = wait(running, return_when=FIRST_COMPLETED, timeout=60)
                if not ready:
                    print("heartbeat", time.time(), len(record["rows"]), list(running.values()), flush=True)
                for future in ready:
                    case = running.pop(future)
                    ph, direct, limber, meta = future.result()
                    path = out / (row_id(case)+".npz")
                    payload = json.dumps(meta, sort_keys=True, allow_nan=False)
                    atomic(path, lambda f: np.savez(f, PH=ph, direct=direct, limber=limber,
                                                   meta=payload, code=identity))
                    _, _, verified = read_row(path, case, identity)
                    record["rows"][path.name] = verified
                    snapshot("partial")
                    print("verified", path.name, verified["elapsed_sec"], flush=True)
        if len(record["rows"]) != len(plan):
            raise ValueError("incomplete shard")
        snapshot("complete")
    except BaseException as exc:
        record["error"] = repr(exc)
        snapshot("error")
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--shard", type=int, required=True, choices=range(16))
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    args = parser.parse_args()
    shard(args.out, args.shard, args.workers)
