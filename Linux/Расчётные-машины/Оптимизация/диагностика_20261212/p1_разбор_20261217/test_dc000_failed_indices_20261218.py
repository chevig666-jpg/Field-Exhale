"""Проверка фикса явного якобиана на всех 21 индексе, упавших в run 50025797528.

Печатает k, время, nfev, конечность и max|Y|.  Допуски и режим — канонические
(cand_R9_tc1e11), фон dc=0, LMAX=120, n_uniform не нужен.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
OPT = HERE.parents[2]
sys.path.insert(0, str(OPT))
import cmb11b as M  # noqa: E402

ROOT = HERE.parents[5]
TAG = "family_m09_dc000_ai1e8"
INDICES = [131, 132, 133, 136, 137, 140, 141, 142, 144, 147, 148, 149,
           152, 153, 156, 157, 158, 160, 163, 164, 165]


def main() -> int:
    grid = np.load(OPT / "grid_step1_khybrid_lowk_k03_2267.npy")
    b = M.Bg(str(ROOT / "Linux/Данные-КМВ" / f"cmb_bg_{TAG}.npz"))
    M.set_h0(M.bg_h(b))
    M.A_TC = 1.0 / 20001.0
    M.A_START = 1e-6
    N = M.make_grid()
    jac = M.jac_pattern(M.LMAX, 3)
    failed = 0
    for i in INDICES:
        k_mpc = float(grid[i])
        k = k_mpc / M.h0()
        stats = {}
        t0 = time.time()
        try:
            Y = M.solve_k(k, b, N, numerical_mode=M.DEFAULT_FAMILY_MODE,
                          stats=stats, jac_sparsity=jac)
            dt = time.time() - t0
            finite = bool(np.isfinite(Y).all())
            print(f"idx={i} k={k_mpc:.12e} {dt:.2f}s "
                  f"nfev_tc={stats.get('nfev_tc')} "
                  f"nfev_full={stats.get('nfev_full')} finite={finite} "
                  f"max|Y|={np.max(np.abs(Y)):.6e}", flush=True)
            if not finite:
                failed += 1
        except Exception as exc:  # noqa: BLE001
            dt = time.time() - t0
            print(f"idx={i} k={k_mpc:.12e} {dt:.2f}s FAIL "
                  f"{type(exc).__name__}: {exc}", flush=True)
            failed += 1
    print(f"failed={failed}/{len(INDICES)}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
