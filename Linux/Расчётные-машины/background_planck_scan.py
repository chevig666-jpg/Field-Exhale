"""Профиль по массе ПРИ ПЛАНОВСКОЙ НОРМИРОВКЕ: фиксированная точка для каждой m.

Ошибка, которую этот скрипт исправляет: в первом прогоне `background_planck.py`
профиль по m считался при Omega_m, найденном для m = 0.9. Но h зависит от m
(0.6760 / 0.6706 / 0.6631 при m = 0.6 / 0.9 / 1.2), значит и omega_c зависит,
значит фиксированная точка у каждой массы своя. Сравнивать chi2 при общем
Omega_m нельзя.

    python background_planck_scan.py 0.9,1.05,1.2,1.35,1.5 0.0 B
"""
import json
import sys

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import background_planck as BP
import profile_m as P

CHI2_LCDM_PLANCK = 10.3484      # из контроля: LCDM при omega_c=0.1200
CHI2_LCDM_FREE = 10.2710


def main():
    masses = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 \
        else [0.9, 1.05, 1.2, 1.35, 1.5]
    dc = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    br = sys.argv[3] if len(sys.argv) > 3 else "B"

    z, val, qty, cov = P.load_desi()

    print(f"LCDM при плановской нормировке: chi2 = {CHI2_LCDM_PLANCK:.4f}")
    print(f"LCDM свободный BAO-фит:         chi2 = {CHI2_LCDM_FREE:.4f}")
    print()
    print(f"  {'m':>5} {'Omega_m':>8} {'h':>7} {'chi2':>8} "
          f"{'dchi2(пл)':>10} {'dchi2(св)':>10} {'w_eff0':>8}")
    print("  " + "-" * 68)

    rows = []
    for m in masses:
        try:
            om = BP.solve(f"m={m:.2f}",
                          lambda x: BP.family_eval(x, m, dc, br, z, val, qty, cov))
            if om is None:
                print(f"  {m:>5.2f}  ⛔ нет фиксированной точки")
                continue
            r = BP.family_eval(om, m, dc, br, z, val, qty, cov)
        except Exception as e:
            print(f"  {m:>5.2f}  ОШИБКА: {str(e)[:50]}")
            continue
        r["m"] = m
        rows.append(r)
        print(f"  {m:>5.2f} {r['om_m']:>8.4f} {r['h']:>7.4f} {r['chi2']:>8.3f} "
              f"{r['chi2']-CHI2_LCDM_PLANCK:>+10.3f} "
              f"{r['chi2']-CHI2_LCDM_FREE:>+10.3f} "
              f"{r['weff0']:>+8.4f}", flush=True)

    if rows:
        b = min(rows, key=lambda r: r["chi2"])
        print()
        print(f"  лучший: m = {b['m']:.2f}, Omega_m = {b['om_m']:.4f}, "
              f"h = {b['h']:.4f}, chi2 = {b['chi2']:.3f}")
        print(f"  к LCDM(планковская): {b['chi2']-CHI2_LCDM_PLANCK:+.3f}")
        print(f"  к LCDM(свободный):   {b['chi2']-CHI2_LCDM_FREE:+.3f}")
        # слияние, а не перезапись: иначе скан по нижним массам затрёт верхние
        path = "/tmp/opencode/run/background_planck_scan.json"
        try:
            old = json.load(open(path))
        except Exception:
            old = []
        merged = {(r["m"], dc, br): r for r in old if isinstance(r, dict)}
        for r in rows:
            merged[(r["m"], dc, br)] = r
        out = sorted(merged.values(), key=lambda r: r["m"])
        json.dump(out, open(path, "w"), indent=1)
        print(f"\nсохранено: {path} ({len(out)} узлов)")


if __name__ == "__main__":
    main()
