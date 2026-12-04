"""Диагностика узла семьи: pulls, вклад бинов, варианты ковариации.

    python profile_pulls.py 0.90            # dc = 0, ветвь B
    python profile_pulls.py 0.90 0.03 B     # произвольный узел сетки

Печатает:
  * chi2 полный / без Lya / диагональный;
  * pull по каждой из 13 компонент;
  * вклад каждого бина в chi2 (по блоку, с учётом корреляции).
Это отвечает на вопрос "на чём семья выигрывает", а не только "на сколько".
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

M_LABEL = float(sys.argv[1]) if len(sys.argv) > 1 else 0.90
DC = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
BRANCH = sys.argv[3] if len(sys.argv) > 3 else "B"
NAMES = ["BGS_DV", "LRG1_DM", "LRG1_DH", "LRG2_DM", "LRG2_DH",
         "LRG3ELG1_DM", "LRG3ELG1_DH", "ELG2_DM", "ELG2_DH",
         "QSO_DM", "QSO_DH",
         # ВНИМАНИЕ: в официальном файле Lyalpha идёт (DH, DM) -- не как у бинов.
         "Lya_DH", "Lya_DM"]


def main():
    z, val, qty, cov = P.load_desi()
    r = S.node(M_LABEL, DC, BRANCH)
    m = r["m"]
    sol = r["_sol"]

    def Efun(zz):
        a = 1.0 / (1.0 + zz)
        u, x, rc = S.state_at(sol, a)
        return math.sqrt(max(S._derived(u, x, rc, a, m)[0], 0.0))

    dm, dh = P.distances(Efun)

    def model(A):
        out = []
        for zi, q in zip(z, qty):
            if q == "DM_over_rs":
                out.append(A * dm(zi))
            elif q == "DH_over_rs":
                out.append(A * dh(zi))
            else:
                out.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1 / 3))
        return np.array(out)

    def chi2(A):
        d = model(A) - val
        return float(d @ np.linalg.solve(cov, d))

    res = minimize_scalar(chi2, bounds=(20.0, 45.0),
                          method="bounded", options=dict(xatol=1e-10))
    A, c2 = res.x, res.fun
    pred = model(A)
    resid = pred - val
    sig = np.sqrt(np.diag(cov))

    blocks = [(0,)] + [(1 + 2 * b, 2 + 2 * b) for b in range(6)]
    c2_block = []
    for blk in blocks:
        idx = np.array(blk)
        rr = resid[idx]
        c2_block.append(float(rr @ np.linalg.solve(cov[np.ix_(idx, idx)], rr)))

    c2_diag = float(np.sum((resid / sig) ** 2))
    c2_nolya = float(sum(c2_block[:6]))

    print(f"m = {M_LABEL:.2f}   M = {2**0.75*M_LABEL:.3f}   "
          f"w_eff(0) = {r['weff0']:+.4f}   R(0) = {r['R0']:.6f}")
    print(f"A = {A:.4f}   chi2 = {c2:.4f}   chi2_diag = {c2_diag:.4f}")
    print()
    print(f"  {'i':>2} {'бина':>12} {'z':>6} {'модель':>10} {'данные':>10} "
          f"{'pull':>7} {'вклад':>7}")
    for i, (zi, q, p, v, s) in enumerate(zip(z, qty, pred, val, sig)):
        blk = 0 if i == 0 else 1 + (i - 1) // 2
        first = (i == 0) or (i == 1 + 2 * (blk - 1))
        contrib = f"{c2_block[blk]:>7.3f}" if first else " " * 7
        print(f"  {i:>2} {NAMES[i]:>12} {zi:>6.3f} {p:>10.4f} {v:>10.4f} "
              f"{(p-v)/s:>+7.2f} {contrib}")

    print()
    print(f"  chi2 по блокам: BGS {c2_block[0]:.3f} | " +
          " | ".join(f"z={z[1+2*b]:.3f} {c2_block[1+b]:.3f}" for b in range(6)))
    print(f"  сумма блоков = {sum(c2_block):.4f}  (должна совпасть с chi2 = {c2:.4f})")
    print()
    print(f"  без Lya (2 компоненты): chi2 = {c2_nolya:.4f}  (полный {c2:.4f})")


if __name__ == "__main__":
    main()
