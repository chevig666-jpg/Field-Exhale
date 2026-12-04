"""Проверка гипотезы: "dchi2 = -3.4" был артефактом перевёрнутого знака r_MH.

Для каждого узла m решает солвер ОДИН раз и считает chi2 в трёх вариантах:
  A) официальные данные + официальная ковариация   (база 10.271)
  B) официальные данные + ПЕРЕВЁРНУТЫЙ знак r_MH    (изолирует знак)
  C) старые данные machine2 + старый знак r_MH      (как было в протоколе)

Если минимум в (B)/(C) даёт dchi2 ~ -3.4 при той же вершине, то прежний
сигнал объясняется знаком корреляции, а не физикой.
"""
import math
import sys
import time

import numpy as np
from scipy.optimize import minimize_scalar

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

Z_OLD = [0.295, 0.510, 0.706, 0.934, 1.321, 1.484, 2.330]
# ВАЖНО: порядок как в официальном файле -- у Lyalpha (D_H, D_M), не (D_M, D_H).
# В machine2.py Lya идёт (DM, DH), поэтому здесь две последние пары переставлены.
DATA_OLD = [7.944, 13.587, 21.863, 17.351, 19.455, 21.574, 17.641,
            27.605, 14.176, 30.519, 12.817, 8.632, 38.988]
ERR_OLD = [0.075, 0.169, 0.427, 0.177, 0.330, 0.152, 0.193,
           0.318, 0.221, 0.760, 0.516, 0.101, 0.531]
CORR_OLD = [0.459, 0.404, 0.416, 0.434, 0.500, 0.431]


def build_cov(sig, corr):
    C = np.zeros((13, 13))
    C[0, 0] = sig[0] ** 2
    for b in range(6):
        i, j = 1 + 2 * b, 2 + 2 * b
        C[i, i] = sig[i] ** 2
        C[j, j] = sig[j] ** 2
        C[i, j] = C[j, i] = corr[b] * sig[i] * sig[j]
    return C


def chi2_with(r, z, val, qty, C):
    sol = r["_sol"]; m = r["m"]

    def Efun(zz):
        a = 1.0 / (1.0 + zz)
        u, x, rc = S.state_at(sol, a)
        return math.sqrt(max(S._derived(u, x, rc, a, m)[0], 0.0))

    dm, dh = P.distances(Efun)

    def g(A):
        out = []
        for zi, q in zip(z, qty):
            if q == "DM_over_rs":
                out.append(A * dm(zi))
            elif q == "DH_over_rs":
                out.append(A * dh(zi))
            else:
                out.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1 / 3))
        d = np.array(out) - val
        return float(d @ np.linalg.solve(C, d))

    res = minimize_scalar(g, bounds=(20.0, 45.0), method="bounded",
                          options=dict(xatol=1e-10))
    return float(res.fun), float(res.x)


def main():
    z, val, qty, cov = P.load_desi()
    sig_new = np.sqrt(np.diag(cov))
    corr_new = [-0.451565, -0.395258, -0.347233, -0.398341, -0.493552, -0.430638]
    C_A = cov
    C_B = build_cov(sig_new, [-c for c in corr_new])
    C_C = build_cov(ERR_OLD, CORR_OLD)

    # эталоны LCDM под каждую ковариацию (те же данные)
    def lcdm_chi2(om, A, val_, C, z_=z, qty_=qty):
        OR = 2.469e-5
        E = lambda zz: math.sqrt(om * (1 + zz) ** 3 + OR + (1 - om - OR))
        dm, dh = P.distances(E)
        out = []
        for zi, q in zip(z_, qty_):
            if q == "DM_over_rs":
                out.append(A * dm(zi))
            elif q == "DH_over_rs":
                out.append(A * dh(zi))
            else:
                out.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1 / 3))
        d = np.array(out) - val_
        return float(d @ np.linalg.solve(C, d))

    base_A = lcdm_chi2(0.2975, 29.5246, val, C_A)
    base_B = lcdm_chi2(0.2975, 29.5246, val, C_B)
    # для варианта C -- своя база: старые данные, старый фит machine2
    base_C = lcdm_chi2(0.3012, 299792.458 / 10120.5, np.array(DATA_OLD), C_C)
    print(f"LCDM (Om=0.2975, A=29.5246): A {base_A:.3f} | B(знак перевёрнут) "
          f"{base_B:.3f} | C(старые данные+старый знак) {base_C:.3f}")

    grid = [float(x) for x in sys.argv[1:]] or [
        0.40, 0.50, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00, 1.10]
    print(f"\n  {'m':>5} {'chi2_A':>8} {'dA':>7} {'chi2_B':>8} {'dB':>7} "
          f"{'chi2_C':>8} {'dC':>7}")
    rows = []
    guess = None
    for m in grid:
        t = time.time()
        r = S.node(m, 0.0, "B", guess=guess)
        guess = abs(r["phi_i"])
        cA, aA = chi2_with(r, z, val, qty, C_A)
        cB, aB = chi2_with(r, z, val, qty, C_B)
        cC, aC = chi2_with(r, z, val, qty, C_C)
        rows.append((m, cA, cB, cC, aA, aB, aC))
        print(f"  {m:>5.2f} {cA:>8.3f} {cA-base_A:>+7.3f} {cB:>8.3f} "
              f"{cB-base_B:>+7.3f} {cC:>8.3f} {cC-base_C:>+7.3f}  "
              f"{time.time()-t:.0f}s", flush=True)

    for lbl, idx in (("A офиц.", 1), ("B знак перевёрнут", 2), ("C старые", 3)):
        best = min(rows, key=lambda r: r[idx])
        base = {1: base_A, 2: base_B, 3: base_C}[idx]
        print(f"\n{lbl}: m={best[0]:.2f}  chi2={best[idx]:.3f}  "
              f"dchi2={best[idx]-base:+.3f}")


if __name__ == "__main__":
    main()
