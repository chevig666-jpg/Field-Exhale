"""Диагностика падения dc=0-контроля на индексе 131 (17.12.2026).

Воспроизводит одну точку k=0.0020897495480133904 Mpc^-1 на фоне
family_m09_dc000_ai1e8 с режимом cand_R9_tc1e11 и печатает состояние
на входе tc-стадии, после tc-стадии и на полной стадии Radau.

Запуск из любого каталога:
  python3 .../diag_dc000_idx131_20261217.py
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve()
OPT = HERE.parents[2]  # .../Оптимизация
sys.path.insert(0, str(OPT))
import cmb11b as M  # noqa: E402

ROOT = HERE.parents[5]
BG = ROOT / "Linux/Данные-КМВ/cmb_bg_family_m09_dc000_ai1e8.npz"
K_MPC = 0.0020897495480133904


def stats(tag: str, y: np.ndarray) -> None:
    y = np.asarray(y)
    finite = np.isfinite(y)
    print(f"{tag}: shape={y.shape} finite={bool(finite.all())} "
          f"max|y|={np.nanmax(np.abs(y)):.6e}")
    if not finite.all():
        bad = np.argwhere(~finite)
        print(f"  non-finite components: {bad[:10].tolist()} "
              f"(count={len(bad)})")
    print(f"  first7={np.array2string(y[:7], precision=6)}")
    print(f"  chi/chip/Phi={y[-3]:.6e} {y[-2]:.6e} {y[-1]:.6e}")


def main() -> int:
    b = M.Bg(str(BG))
    M.set_h0(M.bg_h(b))
    M.A_TC = 1.0 / 20001.0
    M.A_START = 1e-6
    k = K_MPC / M.h0()
    print(f"h0={M.h0():.12f} k={k:.15e} A_TC={M.A_TC:.12e} "
          f"A_START={M.A_START:.3e} LMAX={M.LMAX}")

    N = M.make_grid()
    N0 = np.log(M.A_START)
    Ntc = np.log(M.A_TC)
    t0 = time.time()
    y0 = M.initial_tc_fam(k, b)
    print(f"initial_tc_fam: {time.time()-t0:.2f} s")
    stats("y0", y0)
    print(f"  Phi0={y0[-1]:.15e}")

    eval_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    t0 = time.time()
    s1 = solve_ivp(M.rhs_tc_fam, (N0, Ntc), y0, method="DOP853",
                   rtol=1e-11, atol=1e-16, t_eval=eval_tc, args=(k, b))
    print(f"tc: success={s1.success} msg={s1.message!r} "
          f"nfev={s1.nfev} t[-1]={s1.t[-1]:.6e} "
          f"{time.time()-t0:.2f} s")
    if s1.y.size:
        stats("y(tc end)", s1.y[:, -1])

    if not s1.success:
        return 1
    y1 = M.state_full_from_tc_fam(s1.y[:, -1], k, b)
    stats("y1 (full start)", y1)

    eval_full = np.unique(np.concatenate(
        ([Ntc], N[(N > Ntc) & (N < 0.0)], [0.0])))
    jac = M.jac_pattern(M.LMAX, 3)
    t0 = time.time()
    s2 = solve_ivp(M.rhs_full_fam, (Ntc, 0.0), y1, method="Radau",
                   rtol=1e-9, atol=1e-17, t_eval=eval_full, args=(k, b),
                   jac_sparsity=jac)
    print(f"full: success={s2.success} msg={s2.message!r} "
          f"nfev={s2.nfev} njev={s2.njev} "
          f"t_end={s2.t[-1] if s2.t.size else 'none'} "
          f"{time.time()-t0:.2f} s")
    if s2.y.size:
        stats("y(full end)", s2.y[:, -1])
    return 0 if s2.success else 1


if __name__ == "__main__":
    raise SystemExit(main())
