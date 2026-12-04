"""Постериорная обработка профиля chi2(m) при dc = 0.

Читает /tmp/opencode/run/profile_m.json (или указанный), делает:
  1. квадратичный фит chi2 = a(m-m0)^2 + c в окне вокруг минимума;
  2. m*, M* = 2^(3/4) m*, chi2_min, dchi2 от LCDM;
  3. интервалы по dchi2 = 1, 2.71, 4 (1, 2, 3 sigma для 1 dof);
  4. значимость сигнала: p = 0.5*erfc(sqrt(dchi2/2)), sigma_equiv.

Ничего не додумывает: если парабола плохая (R^2 < 0.99), печатает предупреждение.
"""
import json
import math
import sys

import numpy as np

PATH = sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/run/profile_m.json"


def load(path):
    d = json.load(open(path))
    rows = sorted(d["rows"], key=lambda r: r["m"])
    return d["lcdm"], rows


def parabola(rows, i0, half=2):
    """Квадратичный фит по точкам [i0-half, i0+half]."""
    lo = max(0, i0 - half)
    hi = min(len(rows), i0 + half + 1)
    x = np.array([r["m"] for r in rows[lo:hi]])
    y = np.array([r["chi2"] for r in rows[lo:hi]])
    coef = np.polyfit(x, y, 2)
    a, b, c = coef
    if a <= 0:
        return None
    m0 = -b / (2 * a)
    yhat = np.polyval(coef, x)
    ss_res = float(np.sum((y - yhat) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return dict(a=a, b=b, c=c, m0=m0, chi2_0=float(np.polyval(coef, m0)), r2=r2)


def cross(rows, i0, target):
    """Границы chi2 = target слева и справа от вершины (по сетке)."""
    lo = hi = None
    for i in range(i0, 0, -1):
        a, b = rows[i - 1], rows[i]
        if (a["chi2"] - target) * (b["chi2"] - target) <= 0:
            t = (target - a["chi2"]) / (b["chi2"] - a["chi2"])
            lo = a["m"] + t * (b["m"] - a["m"])
            break
    for i in range(i0, len(rows) - 1):
        a, b = rows[i], rows[i + 1]
        if (a["chi2"] - target) * (b["chi2"] - target) <= 0:
            t = (target - a["chi2"]) / (b["chi2"] - a["chi2"])
            hi = a["m"] + t * (b["m"] - a["m"])
            break
    return lo, hi


def main():
    chi2_lcdm, rows = load(PATH)
    i0 = int(np.argmin([r["chi2"] for r in rows]))
    best = rows[i0]

    print(f"точек: {len(rows)}   сетка m: {rows[0]['m']:.2f} ... {rows[-1]['m']:.2f}")
    print(f"chi2_LCDM = {chi2_lcdm:.4f}")
    print()
    print(f"узел минимума: m = {best['m']:.3f}  M = {best['M']:.3f}  "
          f"chi2 = {best['chi2']:.4f}  dchi2 = {best['chi2']-chi2_lcdm:+.4f}")

    p = parabola(rows, i0, half=2)
    if p is None:
        print("\nпарабола не строится (вершина на краю сетки или a<=0)")
        return
    print(f"\nпарабола по 5 точкам: m0 = {p['m0']:.4f}  "
          f"chi2_min = {p['chi2_0']:.4f}  R^2 = {p['r2']:.6f}")
    print(f"  M0 = 2^(3/4)*m0 = {2**0.75*p['m0']:.4f}")
    if p["r2"] < 0.99:
        print("  ⚠️  парабола плохая: профиль не квадратичный в этом окне")

    dchi2 = p["chi2_0"] - chi2_lcdm
    if dchi2 < 0:
        pval = 0.5 * math.erfc(math.sqrt(-dchi2 / 2))
        print(f"\nсигнал: dchi2 = {dchi2:+.4f} (1 dof)")
        print(f"  p (одностор.) = {pval:.4f}  ->  {math.sqrt(-dchi2):.2f} sigma")
        if -dchi2 < 1.0:
            print(f"  ⚠️  |dchi2| < 1: сигнал НЕ достигает 1 sigma")
    else:
        print(f"\nсигнал: dchi2 = {dchi2:+.4f} -> семья ХУЖЕ LCDM")

    print("\nинтервалы по сетке (от chi2_min параболы):")
    for nsigma, dz in ((1, 1.0), (2, 4.0), (3, 9.0)):
        target = p["chi2_0"] + dz
        lo, hi = cross(rows, i0, target)
        lo_s = f"{lo:.3f}" if lo is not None else "  <  границы сетки"
        hi_s = f"{hi:.3f}" if hi is not None else "  >  границы сетки"
        print(f"  {nsigma} sigma (dchi2={dz:>4.2f}): m in [{lo_s}, {hi_s}]")


if __name__ == "__main__":
    main()
