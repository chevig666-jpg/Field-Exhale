"""G0: сходимость проекции Delta_phi по n_uniform (10000 vs 15000).

Ворота зарегистрированы в prereg_weyl_gate_20261213.md:
|Delta_phi(10000) - Delta_phi(15000)| / max|Delta_phi(15000)| <= 0.05%.
Берётся худшая точка сетки по осцилляции: k = 0.3 Mpc^-1.

Печатает пульс раз в 60 с: длинные тихие прогоны убивает SIGRTMIN.
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M

T0 = time.monotonic()
LAST = [T0]


def pulse(tag=""):
    now = time.monotonic()
    print(f"[пульс {now - T0:7.1f} с] {tag}", flush=True)
    LAST[0] = now


def maybe_pulse(tag=""):
    if time.monotonic() - LAST[0] > 60:
        pulse(tag)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ks", nargs="+", type=float,
                    help="k в Mpc^-1")
    ap.add_argument("--lmax", type=int, default=2708)
    ap.add_argument("--bg", default="cmb_bg_stage1_planck.npz")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    b = M.Bg(str(Path(M.RUN) / args.bg))
    M.set_h0(M.bg_h(b))
    N = M.make_grid()
    print(f"фон {args.bg}: h={M.bg_h(b):.4f}, eta0={b.eta0:.4f}, "
          f"точек сетки {len(N)}", flush=True)
    rows = []
    for k_mpc in args.ks:
        k = k_mpc / M.h0()
        t = time.monotonic()
        Y = M.solve_k(k, b, N)
        s = M.source_grid(k, Y, b, N)
        pulse(f"k={k_mpc:g}: solve+source {time.monotonic() - t:.1f} с")
        p10 = M.weyl_l_uniform(s, args.lmax, k, n_uniform=10000)
        maybe_pulse(f"k={k_mpc:g}: n=10000")
        p15 = M.weyl_l_uniform(s, args.lmax, k, n_uniform=15000)
        pulse(f"k={k_mpc:g}: n=15000")
        ls = np.arange(2, args.lmax + 1)
        den = np.max(np.abs(p15))
        rel = np.abs(p10 - p15) / den
        rel_l = np.abs(p10 - p15) / np.maximum(np.abs(p15), 1e-300)
        print(f"k={k_mpc:g}: max|Δ|/max|Δφ| = {rel.max():.3e}; "
              f"l при max: {ls[np.argmax(rel)]}; "
              f"max|Δ|/|Δφ| = {rel_l.max():.3e} при l={ls[np.argmax(rel_l)]}; "
              f"пик |Δφ| = {den:.3e} при l={ls[np.argmax(np.abs(p15))]}",
              flush=True)
        for ell in (2, 10, 30, 100, 300, 600, 1000, 1500, 2000, 2500, 2708):
            if ell <= args.lmax:
                i = ell - 2
                print(f"   l={ell:5d}  Δφ={p15[i]: .4e}  "
                      f"(10k-15k)/max={rel[i]:.2e}", flush=True)
        rows.append((k_mpc, rel.max(), rel_l.max(), den))
    if args.out:
        np.save(args.out, np.array(rows))
    print("G0:", "PASS" if all(r[1] <= 5e-4 for r in rows) else "FAIL",
          flush=True)


if __name__ == "__main__":
    main()
