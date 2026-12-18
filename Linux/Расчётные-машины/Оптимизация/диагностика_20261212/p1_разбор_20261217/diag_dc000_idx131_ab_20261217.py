"""A/B численной схемы на индексе 131 dc=0 (17.12.2026): плотный Radau,
BDF и LSODA при тех же допусках. Диагностика, не смена режима."""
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
K_MPC = 0.0020897495480133904


def main() -> int:
    b = M.Bg(str(ROOT / "Linux/Данные-КМВ" / f"cmb_bg_{TAG}.npz"))
    M.set_h0(M.bg_h(b))
    M.A_TC = 1.0 / 20001.0
    M.A_START = 1e-6
    k = K_MPC / M.h0()
    N = M.make_grid()
    print(f"k={k:.12e} h0={M.h0():.12e}")

    variants = [
        ("dense Radau", dict(full_method="Radau", jac_sparsity=None)),
        ("BDF dense", dict(full_method="BDF", jac_sparsity=None)),
        ("LSODA", dict(full_method="LSODA", jac_sparsity=None)),
    ]
    for name, kw in variants:
        t0 = time.time()
        stats = {}
        try:
            Y = M.solve_k_fam(k, b, N, stats=stats,
                              rtol1=1e-11, atol1=1e-16,
                              tc_method="DOP853",
                              full_rtol=1e-9, full_atol=1e-17, **kw)
            dt = time.time() - t0
            print(f"{name}: OK {dt:.1f}s nfev_tc={stats.get('nfev_tc')} "
                  f"nfev_full={stats.get('nfev_full')} "
                  f"finite={np.isfinite(Y).all()} max|Y|={np.nanmax(np.abs(Y)):.6e}")
        except Exception as exc:  # noqa: BLE001
            dt = time.time() - t0
            print(f"{name}: FAIL {dt:.1f}s {type(exc).__name__}: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
