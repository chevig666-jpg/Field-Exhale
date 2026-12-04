"""Приор ветвей A/B: сколько корней и какова мера фазового пространства.

Задача (блокер №3 канона): при dc != 0 на каждый узел (m, dc) приходится ДВЕ
модели -- ветвь A (phi_i < 0) и ветвь B (phi_i > 0). Пока нет правила отбора,
веса постериора произвольны.

Здесь считаются два кандидата в правило:

  (a) равные веса. Принцип безразличия на дискретную метку: 1/2 на ветвь.

  (b) веса по мере. Если Omega_phi(0) = 0.70 трактовать не как определение
      модели, а как измерение с допуском, то вес корня
          p ∝ 1/|J|,   J = d Omega_phi(0) / d phi_i.
      Смысл: плоское направление (малый J) означает, что шире диапазон phi_i
      даёт ту же нормировку, то есть больше фазового объёма.

Если |J_A| ~ |J_B|, вопрос снимается: оба правила дают ~50/50, и блокер
закрывается без всякой философии.

Дополнительно: число корней на ветвь. Если у одной ветви корней два, а у
другой один, равные веса на ВЕТВЬ и на КОРЕНЬ -- разные вещи.
"""
import json
import math
import sys
import time

import numpy as np

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import solver as S


def jacobian(m, dc, phi_i, frac_b, h_rel=1e-3):
    """J = d Omega_phi(0)/d phi_i в корне, при фиксированном frac_b."""
    h = max(h_rel * abs(phi_i), 1e-6)
    out = []
    for sgn in (+1, -1):
        sol = S.integrate(m, dc, phi_i + sgn * h, frac_b=frac_b)
        out.append(S.om_phi(sol, 1.0, m))
    return (out[0] - out[1]) / (2.0 * h)


def main():
    grid_m = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 \
        else [0.5, 0.9, 1.5]
    grid_dc = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 \
        else [0.0, 0.05, 0.1]

    rows = []
    print(f"{'m':>5} {'dc':>5} {'ветвь':>5} {'phi_i':>9} {'x0':>8} "
          f"{'w_eff0':>8} {'корней':>6} {'J':>12} {'1/|J|':>9}")
    print("-" * 78)
    for m in grid_m:
        for dc in grid_dc:
            for br in ("B", "A"):
                t = time.time()
                try:
                    r = S.node(m, dc, br)
                except Exception as e:
                    print(f"{m:>5.2f} {dc:>5.2f} {br:>5}  ОШИБКА: {e}")
                    continue
                J = jacobian(m, dc, r["phi_i"], r["frac_b"])
                w = 1.0 / abs(J) if J != 0 else float("inf")
                rows.append(dict(m=m, dc=dc, branch=br, phi_i=r["phi_i"],
                                 x0=r["x0_sqrt6"], weff0=r["weff0"],
                                 roots=r["roots"], J=J, invJ=w,
                                 frac_b=r["frac_b"], R0=r["R0"]))
                print(f"{m:>5.2f} {dc:>5.2f} {br:>5} {r['phi_i']:>+9.5f} "
                      f"{r['x0_sqrt6']:>+8.5f} {r['weff0']:>+8.4f} "
                      f"{r['roots']:>6d} {J:>+12.4e} {w:>9.3e}  "
                      f"{time.time()-t:.0f}s", flush=True)

    print()
    print("веса по ветвям (два правила):")
    print(f"  {'m':>5} {'dc':>5} {'равные':>14} {'по мере 1/|J|':>22}")
    for m in grid_m:
        for dc in grid_dc:
            sel = [r for r in rows if r["m"] == m and r["dc"] == dc]
            if len(sel) != 2:
                continue
            A = next(r for r in sel if r["branch"] == "A")
            B = next(r for r in sel if r["branch"] == "B")
            tot = A["invJ"] + B["invJ"]
            wA = A["invJ"] / tot if tot > 0 else 0.5
            print(f"  {m:>5.2f} {dc:>5.2f}   A 0.500  B 0.500   "
                  f"A {wA:.3f}  B {1-wA:.3f}")

    json.dump(rows, open("/tmp/opencode/run/branch_prior.json", "w"), indent=1)
    print("\nсохранено: /tmp/opencode/run/branch_prior.json")


if __name__ == "__main__":
    main()
