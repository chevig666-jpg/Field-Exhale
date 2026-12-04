"""Цена двух «громких» ошибок в chi2-машине -- для протокола.

Обе ошибки стандартные и обе дают chi2 в тысячи, т.е. ловятся с первого запуска.
Считаем их цену на официальной ковариации DESI DR2, чтобы число было, а не
впечатление.

    python err_cost.py
"""
import math
import sys

import numpy as np
from scipy.integrate import quad

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P

OR_H2 = 2.469e-5
OM = 0.2975
A_SCALE = 29.5246          # c/(H0 rd) лучшего LCDM-фита


def E(z):
    return math.sqrt(OM * (1.0 + z) ** 3 + OR_H2 + (1.0 - OM - OR_H2))


def build(z, qty, mode):
    """mode: ok | intE | zsq | both"""
    out = []
    for zi, q in zip(z, qty):
        if mode in ("ok", "zsq"):
            dm = A_SCALE * quad(lambda x: 1.0 / E(x), 0.0, zi, limit=200)[0]
        else:
            dm = A_SCALE * quad(lambda x: E(x), 0.0, zi, limit=200)[0]
        dh = A_SCALE / E(zi)

        if q == "DM_over_rs":
            out.append(dm)
        elif q == "DH_over_rs":
            out.append(dh)
        elif q == "DV_over_rs":
            if mode in ("ok", "intE"):
                out.append((zi * dm * dm * dh) ** (1.0 / 3.0))
            else:
                out.append(((1.0 + zi) ** 2 * zi * dm * dm * dh) ** (1.0 / 3.0))
        else:
            raise ValueError(q)
    return np.array(out)


def main():
    z, val, qty, cov = P.load_desi()
    print(f"точек: {len(z)}   LCDM Om={OM}, A={A_SCALE}")
    print()
    print(f"  {'вариант':<42} {'chi2':>12}")
    print("  " + "-" * 56)
    for mode, lbl in (
            ("ok",   "правильно: int dz/E, DV^3 = z DM^2 DH"),
            ("intE", "интеграл E вместо 1/E"),
            ("zsq",  "DV^3 = (1+z)^2 z DM^2 DH"),
            ("both", "обе ошибки сразу"),
    ):
        d = build(z, qty, mode) - val
        c2 = float(d @ np.linalg.solve(cov, d))
        print(f"  {lbl:<42} {c2:>12.1f}")

    print()
    print("масштаб ошибок:")
    for zi in (0.295, 0.706, 2.330):
        print(f"  z={zi:.3f}:  E={E(zi):6.3f}  -> int E вместо 1/E завышает D_M "
              f"в ~E^2 = {E(zi)**2:7.1f} раз;  (1+z)^(2/3) = {(1+zi)**(2/3):5.2f}")


if __name__ == "__main__":
    main()
