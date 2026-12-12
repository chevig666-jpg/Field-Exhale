#!/usr/bin/env python3
"""Solver-kernel experiment for one family CMB row (12.12.2026).

Swaps only the full-phase method (production uses Radau) for another
SciPy method through a wrapper around cmb11b.solve_ivp.  The tc phase
stays DOP853, tolerances, background, grid and projection are those of
production.  Writes TH/EH, status and timing to an npz; never touches
the production code or the canonical checkpoints.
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
    ap.add_argument("--index", type=int, required=True)
    ap.add_argument("--grid", default=GRID)
    ap.add_argument("--lmax", type=int, default=1500)
    ap.add_argument("--method", required=True,
                    help="SciPy method for the full phase (Radau by default)")
    ap.add_argument("--bg-tag", default=BG)
    ap.add_argument("--n-uniform", type=int, default=10000)
    ap.add_argument("--out-dir", default=str(Path(M.RUN)))
    args = ap.parse_args()

    bg_path = Path(M.RUN) / f"cmb_bg_{args.bg_tag}.npz"
    b = M.Bg(str(bg_path))
    M.set_h0(M.bg_h(b))
    M.A_START = 1e-6
    M.A_TC = 1.0 / 20001.0
    N = M.make_grid()

    grid = np.load(resolve_grid(args.grid))
    k_mpc = float(grid[args.index])
    k = k_mpc / M.h0()

    orig = M.solve_ivp

    def patched(fun, t_span, y0, method=None, **kw):
        if method == "Radau":
            method = args.method
        return orig(fun, t_span, y0, method=method, **kw)

    M.solve_ivp = patched

    t0 = time.monotonic()
    status = "ok"
    err = ""
    theta = np.zeros(args.lmax - 1)
    e_red = np.zeros(args.lmax - 1)
    try:
        states = M.solve_k_fam(k, b, N, verbose=True)
        source = M.source_grid(k, states, b, N)
        theta = M.theta_l_uniform(source, args.lmax, k,
                                  n_uniform=args.n_uniform)
        e_red = M.E_l_uniform(source, args.lmax, k,
                              n_uniform=args.n_uniform)
    except Exception as exc:  # noqa: BLE001 - the failure itself is data
        status = "failed"
        err = f"{type(exc).__name__}: {exc}"
    elapsed = time.monotonic() - t0

    out = Path(args.out_dir) / (
        f"solver_kernel_{args.method}_idx{args.index}_l{args.lmax}.npz")
    np.savez_compressed(
        out, TH=theta, EH=e_red, status=np.array(status),
        error=np.array(err), elapsed=np.array(elapsed),
        method=np.array(args.method), index=np.array(args.index),
        lmax=np.array(args.lmax), k_mpc=np.array(k_mpc),
        grid=np.array(Path(args.grid).name),
    )
    print(json.dumps({
        "index": args.index, "method": args.method, "status": status,
        "elapsed_s": round(elapsed, 1), "error": err, "out": str(out),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
