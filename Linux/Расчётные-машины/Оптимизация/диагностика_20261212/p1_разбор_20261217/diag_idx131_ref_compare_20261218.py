"""Сравнение нового явного якобиана на idx=131 с ref_R10 и плотным BDF.

Фон dc=0, k=2.0897495480133904e-3 Мпк^-1, LMAX=120, канонические допуски.
Печатает время, nfev, max|Y| и максимальные расхождения TH/EH/PH
(l<=1500, n_uniform=10000) между cand_R9_tc1e11, ref_R10 и BDF.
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
K_MPC = 0.0020897495480133904


def main() -> int:
    b = M.Bg(str(ROOT / "Linux/Данные-КМВ" / f"cmb_bg_{TAG}.npz"))
    M.set_h0(M.bg_h(b))
    M.A_TC = 1.0 / 20001.0
    M.A_START = 1e-6
    M.LMAX = 120
    k = K_MPC / M.h0()
    N = M.make_grid()
    jac = M.jac_pattern_family(M.LMAX)

    def solve(mode):
        st = {}
        t0 = time.time()
        Y = M.solve_k(k, b, N, numerical_mode=mode, stats=st,
                      jac_sparsity=jac)
        dt = time.time() - t0
        print(f"{mode}: {dt:.2f}s nfev_tc={st['nfev_tc']} "
              f"nfev_full={st['nfev_full']} finite={bool(np.isfinite(Y).all())} "
              f"max|Y|={np.max(np.abs(Y)):.12e}", flush=True)
        return Y

    Y1 = solve("cand_R9_tc1e11")
    Y2 = solve("ref_R10")
    st = {}
    t0 = time.time()
    Yb = M.solve_k_fam(k, b, N, stats=st, rtol1=1e-11, atol1=1e-16,
                       tc_method="DOP853", full_method="BDF",
                       full_rtol=1e-9, full_atol=1e-17, jac_sparsity=None)
    dt = time.time() - t0
    print(f"BDF dense: {dt:.2f}s nfev_tc={st['nfev_tc']} "
          f"nfev_full={st['nfev_full']} finite={bool(np.isfinite(Yb).all())} "
          f"max|Y|={np.max(np.abs(Yb)):.12e}", flush=True)
    for name, Y in [("ref_R10", Y2), ("BDF", Yb)]:
        d = np.abs(Y - Y1)
        i = np.unravel_index(np.argmax(d), d.shape)
        print(f"{name} vs cand_R9: max|dY|={d.max():.6e} at {i}", flush=True)

    out = {}
    for name, Y in [("new", Y1), ("ref_R10", Y2), ("BDF", Yb)]:
        src = M.source_grid(k, Y, b, N)
        th = M.theta_l_uniform(src, 1500, k, n_uniform=10000)
        eh = M.E_l_uniform(src, 1500, k, n_uniform=10000)
        ph = M.weyl_l_uniform(src, 1500, k, n_uniform=10000)
        out[name] = {"TH": th, "EH": eh, "PH": ph}
        print(f"{name} max|TH|={np.max(np.abs(th)):.12e} "
              f"max|EH|={np.max(np.abs(eh)):.12e} "
              f"max|PH|={np.max(np.abs(ph)):.12e}", flush=True)
    for name in ["ref_R10", "BDF"]:
        for lab in ["TH", "EH", "PH"]:
            ref = out["new"][lab]
            arr = out[name][lab]
            d = np.abs(arr - ref)
            rel = d / np.maximum(np.abs(ref), 1e-300)
            i = int(np.argmax(rel))
            print(f"{name} {lab}: maxabs={d.max():.6e} "
                  f"maxrel={rel.max():.6e} arg={i} argabs={int(np.argmax(d))}",
                  flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
