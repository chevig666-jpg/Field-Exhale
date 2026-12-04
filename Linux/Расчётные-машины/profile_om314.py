"""Профиль chi2(m) при dc = 0 в КОНФИГУРАЦИИ ПРОТОКОЛА: Omega_m = 0.314.

Протокол (hystory.md, глава 2c-3.3.1) считал chi2 при ФИКСИРОВАННОМ фоне
Omega_m = 0.314, h = 0.68 и получал dchi2 = -3.4. Здесь тот же опыт на
официальной ковариации DESI DR2.

Фон задаётся через Omega_phi(0): Omega_m = 1 - Omega_phi - Omega_r.
    Omega_m = 0.314  ->  Omega_phi(0) = 0.6859

Сравниваем ДВА базиса:
  * LCDM с тем же Omega_m = 0.314  (так считал протокол) -> chi2 = 13.74
  * LCDM с Omega_m свободным        (честная база)       -> chi2 = 10.27
Если dchi2 относительно первого ~ -3.4, а относительно второго ~ -1.4,
то "сигнал -3.4" -- это возврат плохо нормированного Omega_m, а не выигрыш
над LCDM.
"""
import math
import sys

import numpy as np
from scipy.optimize import minimize_scalar

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

OM_TARGET = 0.314
S.OPHI0 = 1.0 - OM_TARGET - S.OR0      # 0.6859085


def chi2_A(r, z, val, qty, cov):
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
        return float(d @ np.linalg.solve(cov, d))

    res = minimize_scalar(g, bounds=(20.0, 45.0), method="bounded",
                          options=dict(xatol=1e-10))
    return float(res.fun), float(res.x)


def main():
    z, val, qty, cov = P.load_desi()
    OR = 2.469e-5

    def lcdm(om):
        E = lambda zz: math.sqrt(om * (1 + zz) ** 3 + OR + (1 - om - OR))
        dm, dh = P.distances(E)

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
            return float(d @ np.linalg.solve(cov, d))
        r = minimize_scalar(g, bounds=(20.0, 45.0), method="bounded",
                            options=dict(xatol=1e-10))
        return float(r.fun), float(r.x)

    base_same, A_same = lcdm(OM_TARGET)
    base_free, A_free = lcdm(0.2975)
    print(f"база: LCDM(Om={OM_TARGET}) chi2={base_same:.3f} A={A_same:.4f}")
    print(f"      LCDM(Om=0.2975)     chi2={base_free:.3f} A={A_free:.4f}")
    print(f"фон семьи: Om_phi0={S.OPHI0:.6f} -> Om_m={1-S.OPHI0-S.OR0:.4f}")
    print()
    print(f"  {'m':>5} {'chi2':>8} {'A':>8} {'dchi2(свой Om)':>15} "
          f"{'dchi2(честная)':>15}")

    grid = [float(x) for x in sys.argv[1:]] or [
        0.40, 0.50, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00, 1.10]
    rows = []
    guess = None
    for m in grid:
        r = S.node(m, 0.0, "B", guess=guess)
        guess = abs(r["phi_i"])
        c2, A = chi2_A(r, z, val, qty, cov)
        rows.append((m, c2, A, r["weff0"]))
        print(f"  {m:>5.2f} {c2:>8.3f} {A:>8.4f} {c2-base_same:>+15.3f} "
              f"{c2-base_free:>+15.3f}", flush=True)

    best = min(rows, key=lambda r: r[1])
    print(f"\nвершина: m={best[0]:.2f} chi2={best[1]:.3f} w_eff={best[3]:+.4f}")
    print(f"  dchi2 к LCDM(Om=0.314) = {best[1]-base_same:+.3f}")
    print(f"  dchi2 к LCDM(лучший)   = {best[1]-base_free:+.3f}")


if __name__ == "__main__":
    main()
