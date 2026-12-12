#!/usr/bin/env python3
"""Pole trace for one family CMB row (12.12.2026).

The family Poisson denominator is  denom = 2 k^2 (1 - lam),
lam = 3 a^2 E^2 x^2 / k^2.  The ODE fails when lam approaches 1.
This script wraps cmb11b.metric_fam, records max(lam), min|denom| and
the scale factor where they occur along the trajectory, and runs one
row with the production background and settings.  No projection.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

import cmb11b as M

HERE = Path(__file__).resolve().parent
OPT = HERE.parent
BG = "family_m09_dc006_ai1e8"
GRID = "grid_step1_khybrid_lowk_1606.npy"


def resolve_grid(name):
    p = Path(name)
    if p.is_absolute():
        return p
    for base in (Path.cwd(), OPT):
        q = base / name
        if q.exists():
            return q
    raise FileNotFoundError(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", type=int)
    ap.add_argument("--k-mpc", type=float)
    ap.add_argument("--grid", default=GRID)
    ap.add_argument("--method", default="Radau",
                    help="full-phase method (Radau is production)")
    ap.add_argument("--bg-tag", default=BG)
    ap.add_argument("--out-dir", default=str(Path(M.RUN)))
    args = ap.parse_args()
    if args.index is None and args.k_mpc is None:
        ap.error("need --index or --k-mpc")

    bg_path = Path(M.RUN) / f"cmb_bg_{args.bg_tag}.npz"
    b = M.Bg(str(bg_path))
    M.set_h0(M.bg_h(b))
    M.A_START = 1e-6
    M.A_TC = 1.0 / 20001.0
    N = M.make_grid()

    if args.k_mpc is not None:
        k_mpc = float(args.k_mpc)
    else:
        k_mpc = float(np.load(resolve_grid(args.grid))[args.index])
    k = k_mpc / M.h0()

    rec = {"max_lam": -np.inf, "a_at_max": np.nan,
           "min_lam": np.inf, "a_at_min_lam": np.nan,
           "min_abs_denom": np.inf, "a_at_min": np.nan,
           "phi_at_min": np.nan, "below": 0, "calls": 0}
    orig = M.metric_fam

    def wrapped(*a, **kw):
        kk = float(a[10]); aa = float(a[11]); xx = float(a[20]); EE = float(a[21])
        lam = 3.0 * aa * aa * EE * EE * xx * xx / (kk * kk)
        den = 2.0 * kk * kk * (1.0 - lam)
        rec["calls"] += 1
        if lam > rec["max_lam"]:
            rec["max_lam"] = lam
            rec["a_at_max"] = aa
        if lam < rec["min_lam"]:
            rec["min_lam"] = lam
            rec["a_at_min_lam"] = aa
        if lam < 1.0:
            rec["below"] += 1
        out = orig(*a, **kw)
        if abs(den) < rec["min_abs_denom"]:
            rec["min_abs_denom"] = abs(den)
            rec["a_at_min"] = aa
            rec["phi_at_min"] = float(out[0])
        return out

    M.metric_fam = wrapped
    if args.method != "Radau":
        orig_ivp = M.solve_ivp

        def patched(fun, t_span, y0, method=None, **kw):
            if method == "Radau":
                method = args.method
            return orig_ivp(fun, t_span, y0, method=method, **kw)

        M.solve_ivp = patched

    t0 = time.monotonic()
    status = "ok"
    err = ""
    states = None
    try:
        states = M.solve_k_fam(k, b, N, verbose=True)
    except Exception as exc:  # noqa: BLE001 - failure is the measurement
        status = "failed"
        err = f"{type(exc).__name__}: {exc}"
    elapsed = time.monotonic() - t0

    gmin = gmin_a = gmax = gmax_a = np.nan
    if states is not None:
        aa = np.exp(N)
        hc = np.array([float(b.Hc(n)) for n in N])
        xx = np.array([float(b.x(n)) for n in N])
        ee = hc / aa
        lam_grid = 3.0 * aa * aa * ee * ee * xx * xx / (k * k)
        j = int(np.argmin(lam_grid)); gmin = float(lam_grid[j]); gmin_a = float(aa[j])
        j = int(np.argmax(lam_grid)); gmax = float(lam_grid[j]); gmax_a = float(aa[j])

    out = Path(args.out_dir) / (
        f"pole_trace_{args.method}_idx{args.index if args.index is not None else 'k'}"
        f"_{k_mpc:.6e}.npz")
    np.savez_compressed(
        out, max_lam=np.array(rec["max_lam"]),
        a_at_max=np.array(rec["a_at_max"]),
        min_lam=np.array(rec["min_lam"]),
        a_at_min_lam=np.array(rec["a_at_min_lam"]),
        below=np.array(rec["below"]),
        grid_min_lam=np.array(gmin), grid_a_min=np.array(gmin_a),
        grid_max_lam=np.array(gmax), grid_a_max=np.array(gmax_a),
        min_abs_denom=np.array(rec["min_abs_denom"]),
        a_at_min=np.array(rec["a_at_min"]),
        phi_at_min=np.array(rec["phi_at_min"]),
        calls=np.array(rec["calls"]), status=np.array(status),
        error=np.array(err), elapsed=np.array(elapsed),
        method=np.array(args.method),
        index=np.array(args.index if args.index is not None else -1),
        k_mpc=np.array(k_mpc),
    )
    print(json.dumps({
        "index": args.index, "k_mpc": k_mpc, "method": args.method,
        "status": status, "max_lam": rec["max_lam"],
        "a_at_max": rec["a_at_max"],
        "min_lam": rec["min_lam"], "a_at_min_lam": rec["a_at_min_lam"],
        "below": rec["below"],
        "grid_min_lam": gmin, "grid_a_min": gmin_a,
        "grid_max_lam": gmax, "grid_a_max": gmax_a,
        "min_abs_denom": rec["min_abs_denom"],
        "a_at_min": rec["a_at_min"],
        "phi_at_min": rec["phi_at_min"], "calls": rec["calls"],
        "elapsed_s": round(elapsed, 1), "error": err, "out": str(out),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
