"""Разбивка времени compute_one по частям (solve, source, Theta, E, Phi).

Нужна, чтобы обновить бюджет до прогона: PH удваивает стоимость проекций,
а lmax вырос с 2508 до 2708.  Одна дешёвая точка (по умолчанию k = 0.003).
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import cmb11b as M  # noqa: E402

T0 = time.monotonic()


def pulse(tag):
    print(f"[пульс {time.monotonic() - T0:7.1f} с] {tag}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=float, nargs="+", default=[0.003])
    ap.add_argument("--lmax", type=int, default=2708)
    ap.add_argument("--n-uniform", type=int, default=10000)
    ap.add_argument("--bg", default="cmb_bg_family_m09_dc006_ai1e8.npz")
    args = ap.parse_args()

    b = M.Bg(str(Path(M.RUN) / args.bg))
    M.set_h0(M.bg_h(b))
    N = M.make_grid()
    print(f"h={M.bg_h(b):.5f}, H0_MPC={M.h0():.6e}, h0^-1={1/M.h0():.1f} "
          f"Mpc, точек {len(N)}, lmax={args.lmax}", flush=True)
    for k_mpc in args.k:
        k = k_mpc / M.h0()
        t = time.monotonic()
        Y = M.solve_k(k, b, N)
        t1 = time.monotonic()
        s = M.source_grid(k, Y, b, N)
        t2 = time.monotonic()
        th = M.theta_l_uniform(s, args.lmax, k, n_uniform=args.n_uniform)
        t3 = time.monotonic()
        e = M.E_l_uniform(s, args.lmax, k, n_uniform=args.n_uniform)
        t4 = time.monotonic()
        ph = M.weyl_l_uniform(s, args.lmax, k, n_uniform=args.n_uniform)
        t5 = time.monotonic()
        print(f"k={k_mpc:g}: solve {t1-t:.1f}  source {t2-t1:.1f}  "
              f"Theta {t3-t2:.1f}  E {t4-t3:.1f}  Phi {t5-t4:.1f}  "
              f"итого {t5-t:.1f} с", flush=True)
        print(f"   max|Theta|={np.max(np.abs(th)):.3e}  "
              f"max|E|={np.max(np.abs(e)):.3e}  "
              f"max|Phi|={np.max(np.abs(ph)):.3e}", flush=True)
        pulse(f"k={k_mpc:g}")


if __name__ == "__main__":
    main()
