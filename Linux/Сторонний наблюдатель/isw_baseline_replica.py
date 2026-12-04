"""Независимая репликация базовой линии ISW (канон §4.7).
Алиса AI, 03.12.2026. Контейнер: изолированный, numpy/scipy.

Считает Phi0/Phi_rec = r для трёх фонов канона §4.7:
    EdS            (Om=1)              -> r = 1, ISW = 0
    matter+Lambda  (Om=0.300, Or=0)    -> r_norad = 0.778997
    LCDM           (Om=0.300, Or>0)    -> r_pure  = 0.637484

Метод:
    Рост D(ln a):  D'' + (2 + dlnH/dlna) D' = (3/2) Om(a) D,
    dlnH/dlna = 0.5 * dln(E2)/dlna  (ВНИМАНИЕ: фактор 1/2 обязателен;
    без него EdS даёт r = 318 вместо 1 -- ошибка первого прогона).
    Старт из радиационной эры (a_start) в режиме Месжароша D ~ ln a,
    DOP853, dense_output.
    Phi(a) ~ D(a)/a  =>  r = a_rec * D(a=1)/D(a_rec),  a_rec = 1/1100.

    Or для LCDM не задаётся, а НАХОДИТСЯ бисекцией из условия r = 0.637484.

A = 2(1-r); артефакт 0.78: A(0.78)/A(LCDM) = 0.6096 -> старое нормирование
занижало ISW в 1.640 раза (канон §4.7).

Запуск: python3 isw_baseline_replica.py
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

A_REC = 1.0 / 1100.0          # конвенция канона (z_rec = 1100)
TARGET_LCDM = 0.637484        # канонический r_pure


def solve_r(Om0, Or0, a_start=1e-6, rtol=1e-9, a_rec=A_REC):
    N0 = np.log(a_start)
    def rhs(N, y):
        a = np.exp(N)
        r4 = Or0 * a**-4
        r3 = Om0 * a**-3
        E2 = r4 + r3 + (1.0 - Om0 - Or0)
        Om_a = r3 / E2
        dH = 0.5 * (-4.0 * r4 - 3.0 * r3) / E2
        D, Dp = y
        return (Dp, 1.5 * Om_a * D - (2.0 + dH) * Dp)
    sol = solve_ivp(rhs, (N0, 0.0), (0.0, 1.0), method="DOP853",
                    rtol=rtol, atol=1e-12, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    Drec, D1 = sol.sol([np.log(a_rec), 0.0])[0]
    return a_rec * D1 / Drec


def main():
    print("=== Базовая линия ISW (канон §4.7) ===")
    r_eds = solve_r(1.0, 0.0)
    print(f"EdS:               r = {r_eds:.6f}   (канон 1.000000)")
    r_norad = solve_r(0.300, 0.0)
    print(f"matter+Lambda:     r = {r_norad:.6f}   (канон 0.778997)")
    f = lambda Or: solve_r(0.300, Or) - TARGET_LCDM
    Or_star = brentq(f, 1e-7, 5e-4, xtol=1e-10)
    r_lcdm = solve_r(0.300, Or_star)
    print(f"LCDM:   Or* = {Or_star:.6e}  ->  r = {r_lcdm:.6f}   (канон {TARGET_LCDM})")
    print(f"        Or* h^2 (h=0.675) = {Or_star*0.675**2:.3e}"
          "  [стандарт: фотоны + N_eff=3.046]")
    A_l = 2 * (1 - r_lcdm); A_n = 2 * (1 - r_norad)
    print(f"A(LCDM)     = {A_l:.6f}   (канон 0.725033)")
    print(f"A(0.78)     = {A_n:.6f}   (канон 0.442005)")
    print(f"A(0.78)/A(LCDM) = {A_n / A_l:.6f}   (канон 0.609635)")
    print(f"фактор занижения ISW = {A_l / A_n:.4f}   (канон 1.640)")


if __name__ == "__main__":
    main()
