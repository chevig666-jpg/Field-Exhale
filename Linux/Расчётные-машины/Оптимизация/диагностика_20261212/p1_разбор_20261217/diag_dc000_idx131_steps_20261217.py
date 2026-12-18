"""Пошаговая диагностика Radau на индексе 131 для dc=0 (17.12.2026).

Доводит полную стадию до падения, печатает t, max|y| и последний RHS.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate._ivp.radau import Radau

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
    N0 = np.log(M.A_START); Ntc = np.log(M.A_TC)
    y0 = M.initial_tc_fam(k, b)
    eval_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    s1 = solve_ivp(M.rhs_tc_fam, (N0, Ntc), y0, method="DOP853",
                   rtol=1e-11, atol=1e-16, t_eval=eval_tc, args=(k, b))
    y1 = M.state_full_from_tc_fam(s1.y[:, -1], k, b)
    print(f"tc success={s1.success} nfev={s1.nfev}; "
          f"k={k:.12e}; max|y1|={np.max(np.abs(y1)):.6e}")

    jac = M.jac_pattern(M.LMAX, 3)
    sol = Radau(lambda t, y: M.rhs_full_fam(t, y, k, b), Ntc, y1, 0.0,
                rtol=1e-9, atol=1e-17, jac_sparsity=jac)
    print(f"start t={sol.t:.12e} max|y|={np.max(np.abs(sol.y)):.6e} "
          f"max|f|={np.max(np.abs(sol.f)):.6e}")

    for step in range(1, 50001):
        try:
            sol.step()
        except Exception as exc:  # noqa: BLE001
            print(f"FAIL step={step} t={sol.t:.12e} "
                  f"max|y|={np.max(np.abs(sol.y)):.6e} "
                  f"finite={np.isfinite(sol.y).all()} "
                  f"nfev={sol.nfev} njev={sol.njev} nlu={sol.nlu} "
                  f"EXC {type(exc).__name__}: {exc}")
            f = sol.f
            print(f"  f finite={np.isfinite(f).all()} max|f|="
                  f"{np.nanmax(np.abs(f)):.6e}")
            if not np.isfinite(f).all():
                print("  non-finite f at", np.argwhere(~np.isfinite(f)).ravel()[:20])
            Jd = sol.J.toarray() if hasattr(sol.J, "toarray") else np.asarray(sol.J)
            print(f"  J finite={np.isfinite(Jd).all()} "
                  f"max|J|={np.nanmax(np.abs(Jd)):.6e}")
            if not np.isfinite(Jd).all():
                print("  non-finite J at", np.argwhere(~np.isfinite(Jd))[:10].tolist())
            print(f"  y first7={np.array2string(sol.y[:7], precision=6)}")
            print(f"  chi/chip/Phi={sol.y[-3]:.6e} {sol.y[-2]:.6e} {sol.y[-1]:.6e}")
            return 1
        if step % 500 == 0:
            print(f"step {step}: t={sol.t:.9e} "
                  f"max|y|={np.max(np.abs(sol.y)):.6e} "
                  f"nfev={sol.nfev} njev={sol.njev} nlu={sol.nlu}")
        if sol.status == "finished":
            print(f"finished step={step} t={sol.t:.12e} "
                  f"max|y|={np.max(np.abs(sol.y)):.6e}")
            return 0
    print("limit reached without failure")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
