"""Постериорная обработка сетки (m, dc, ветвь) -- "как будто MCMC", но честно.

Читает grid_mdc.json и делает то, что делает сэмплер, только без сэмплера:

  1. профиль chi2 по dc (минимум по m и ветви) -- главный вопрос: помогает ли канал;
  2. профиль chi2 по m (минимум по dc и ветви);
  3. двумерную карту chi2(m, dc) с уровнями dchi2 = 1, 4, 9;
  4. AIC/BIC против LCDM с учётом числа параметров;
  5. веса ветвей -- двумя правилами (равные и по мере 1/|J|, если есть).

Никаких сглаживаний и интерполяций: только то, что реально посчитано.
"""
import json
import math
import sys

import numpy as np

PATH = sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/run/grid_mdc.json"
CHI2_LCDM = 10.271041002504656
N_DATA = 13
DOF_LCDM = N_DATA - 2


def load(path):
    rows = json.load(open(path))
    return [r for r in rows if r.get("ok")]


def main():
    rows = load(PATH)
    if not rows:
        print("нет удачных узлов")
        return

    dcs = sorted({r["dc"] for r in rows})
    ms = sorted({r["m"] for r in rows})
    best = min(rows, key=lambda r: r["chi2"])
    c2min = best["chi2"]

    print(f"узлов: {len(rows)}   m: {ms}   dc: {dcs}")
    print(f"LCDM: chi2 = {CHI2_LCDM:.4f} (dof {DOF_LCDM})")
    print(f"лучший узел: m = {best['m']}, dc = {best['dc']}, "
          f"ветвь {best['branch']}, chi2 = {best['chi2']:.4f}")
    print(f"  dchi2 к LCDM = {best['chi2']-CHI2_LCDM:+.4f}")
    print(f"  w_eff(0) = {best['weff0']:+.4f}   x0 = {best['x0']:+.4f}")

    print("\nпрофиль по dc (минимум по m и ветви):")
    print(f"  {'dc':>6} {'chi2_min':>9} {'dchi2':>8} {'m*':>6} {'ветвь':>6}")
    for dc in dcs:
        sel = [r for r in rows if r["dc"] == dc]
        b = min(sel, key=lambda r: r["chi2"])
        print(f"  {dc:>6.3f} {b['chi2']:>9.3f} {b['chi2']-c2min:>+8.3f} "
              f"{b['m']:>6.2f} {b['branch']:>6}")

    print("\nпрофиль по m (минимум по dc и ветви):")
    print(f"  {'m':>6} {'chi2_min':>9} {'dchi2':>8} {'dc*':>6} {'ветвь':>6}")
    for m in ms:
        sel = [r for r in rows if r["m"] == m]
        b = min(sel, key=lambda r: r["chi2"])
        print(f"  {m:>6.2f} {b['chi2']:>9.3f} {b['chi2']-c2min:>+8.3f} "
              f"{b['dc']:>6.3f} {b['branch']:>6}")

    # карта
    print("\nкарта chi2(m, dc) (минимум по ветвям), dchi2 к лучшему узлу:")
    head = "  " + "".join(f"{dc:>9.3f}" for dc in dcs)
    print(f"  {'m\\dc':>6}" + head[2:])
    for m in ms:
        line = f"  {m:>6.2f}"
        for dc in dcs:
            sel = [r for r in rows if r["m"] == m and r["dc"] == dc]
            if not sel:
                line += f"{'--':>9}"
            else:
                b = min(sel, key=lambda r: r["chi2"])
                line += f"{b['chi2']-c2min:>+9.3f}"
        print(line)

    # AIC/BIC
    print("\nинформационные критерии:")
    for lbl, k, chi2 in (
            ("LCDM (Om, A)", 2, CHI2_LCDM),
            ("семья dc=0 (m, A)", 2,
             min((r["chi2"] for r in rows if r["dc"] == 0.0), default=float("nan"))),
            ("семья dc!=0 (m, dc, A)", 3, c2min)):
        if not math.isfinite(chi2):
            continue
        aic = chi2 + 2 * k
        bic = chi2 + k * math.log(N_DATA)
        print(f"  {lbl:>26}: chi2={chi2:7.3f}  k={k}  "
              f"AIC={aic:7.3f}  BIC={bic:7.3f}")

    # веса ветвей
    print("\nвеса ветвей на узлах dc != 0:")
    print(f"  {'m':>6} {'dc':>6} {'chi2_A':>8} {'chi2_B':>8} "
          f"{'равные':>8} {'по мере':>8}")
    for m in ms:
        for dc in dcs:
            if dc == 0.0:
                continue
            sel = [r for r in rows if r["m"] == m and r["dc"] == dc]
            if len(sel) != 2:
                continue
            A = next((r for r in sel if r["branch"] == "A"), None)
            B = next((r for r in sel if r["branch"] == "B"), None)
            if not A or not B:
                continue
            print(f"  {m:>6.2f} {dc:>6.3f} {A['chi2']:>8.3f} {B['chi2']:>8.3f} "
                  f"{'0.500/0.500':>8} {'см. branch_prior':>8}")


if __name__ == "__main__":
    main()
