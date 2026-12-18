"""Проверка явного разреженного якобиана (линейный RHS) для Radau на idx=131
dc=0 (17.12.2026). Диагностика; production-код не меняется.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize._numdiff import group_columns
from scipy.sparse import csc_matrix

HERE = Path(__file__).resolve()
OPT = HERE.parents[2]
sys.path.insert(0, str(OPT))
import cmb11b as M  # noqa: E402

ROOT = HERE.parents[5]
TAG = "family_m09_dc000_ai1e8"
K_MPC = 0.0020897495480133904


def make_jac_full(k, b, pattern):
    n = pattern.shape[0]
    groups = group_columns(pattern)
    ng = int(groups.max()) + 1
    cols_of = [np.where(groups == g)[0] for g in range(ng)]
    rows_of = [pattern.indices[pattern.indptr[j]:pattern.indptr[j + 1]]
               for j in range(n)]
    calls = {"n": 0}

    def jac(t, y, *args):
        calls["n"] += 1
        zero = np.zeros(n)
        f0 = M.rhs_full_fam(t, zero, k, b)
        r_all, c_all, v_all = [], [], []
        for cols in cols_of:
            yt = np.zeros(n)
            yt[cols] = 1.0
            df = M.rhs_full_fam(t, yt, k, b) - f0
            for j in cols:
                rr = rows_of[j]
                if len(rr):
                    r_all.append(rr)
                    c_all.append(np.full(len(rr), j))
                    v_all.append(df[rr])
        J = csc_matrix((np.concatenate(v_all),
                        (np.concatenate(r_all), np.concatenate(c_all))),
                       shape=(n, n))
        return J

    return jac, calls


def main() -> int:
    b = M.Bg(str(ROOT / "Linux/Данные-КМВ" / f"cmb_bg_{TAG}.npz"))
    M.set_h0(M.bg_h(b))
    M.A_TC = 1.0 / 20001.0
    M.A_START = 1e-6
    k = K_MPC / M.h0()
    N = M.make_grid()
    N0 = np.log(M.A_START); Ntc = np.log(M.A_TC)
    y0 = M.initial_tc_fam(k, b)
    ev_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    t0 = time.time()
    s1 = solve_ivp(M.rhs_tc_fam, (N0, Ntc), y0, method="DOP853",
                   rtol=1e-11, atol=1e-16, t_eval=ev_tc, args=(k, b))
    y1 = M.state_full_from_tc_fam(s1.y[:, -1], k, b)
    pattern = M.jac_pattern(M.LMAX, 3)
    jac, calls = make_jac_full(k, b, pattern)
    # Проверка линейности RHS на старте полной стадии
    f_zero = M.rhs_full_fam(Ntc, np.zeros_like(y1), k, b)
    f_one = M.rhs_full_fam(Ntc, y1, k, b)
    J = jac(Ntc, y1)
    lin_err = np.max(np.abs(f_one - (J @ y1 + f_zero)))
    print(f"linearity check: max|f(y1)-(J y1 + f0)|={lin_err:.3e} "
          f"max|f|={np.max(np.abs(f_one)):.3e} njev={calls['n']}")
    ev_full = np.unique(np.concatenate(
        ([Ntc], N[(N > Ntc) & (N < 0.0)], [0.0])))
    t0 = time.time()
    s2 = solve_ivp(M.rhs_full_fam, (Ntc, 0.0), y1, method="Radau",
                   rtol=1e-9, atol=1e-17, t_eval=ev_full, args=(k, b),
                   jac=jac)
    dt = time.time() - t0
    print(f"Radau+jac: success={s2.success} msg={s2.message!r} "
          f"nfev={s2.nfev} njev={calls['n']} {dt:.1f}s")
    if not s2.success:
        return 1
    Nsol = np.concatenate([s1.t, s2.t[1:]])
    Ytc = np.column_stack([
        M.state_full_from_tc_fam(s1.y[:, i], k, b)
        for i in range(s1.y.shape[1])])
    Ysol = np.concatenate([Ytc, s2.y[:, 1:]], axis=1)
    idx = np.searchsorted(Nsol, N)
    Y = Ysol[:, idx]
    print(f"Y finite={np.isfinite(Y).all()} max|Y|={np.max(np.abs(Y)):.6e}")

    # Сравнение с BDF при тех же допусках
    stats = {}
    t0 = time.time()
    Yb = M.solve_k_fam(k, b, N, stats=stats, rtol1=1e-11, atol1=1e-16,
                       tc_method="DOP853", full_method="BDF",
                       full_rtol=1e-9, full_atol=1e-17, jac_sparsity=None)
    print(f"BDF: {time.time()-t0:.1f}s nfev_full={stats.get('nfev_full')}")
    diff = np.abs(Y - Yb)
    rel = diff / np.maximum(np.abs(Yb), 1e-300)
    print(f"Radau+jac vs BDF: max|diff|={np.max(diff):.3e} "
          f"max rel={np.max(rel):.3e} @ {np.unravel_index(np.argmax(rel), rel.shape)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
