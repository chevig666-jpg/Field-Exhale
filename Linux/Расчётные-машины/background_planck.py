"""Шаг 1: перенормировка фона на Planck (протокол §4.1 канона).

Фиксированная точка по Ωm:  фон задаётся не руками (Ωb=0.05, Ωφ(0)=0.70),
а планковскими omega_b = 0.02237 и omega_c = 0.1200.

    Omega_b = f_b * Omega_m,   Omega_c = f_c * Omega_m
    f_b = 0.186417/1.186417 = 0.157126,  f_c = 0.842874

Для каждого Ωm:
  1. Omega_phi(0) = 1 - Omega_m - Omega_r  -- нормировка солвера;
  2. узел солвера -> E(a) -> фит BAO по одной константе A = c/(H0 rd);
  3. r_d = 147.09 Мпк (Planck), h = c/(A r_d);
  4. omega_c = Omega_c h^2.  Ищется Omega_m, при котором omega_c = 0.1200.

Уравнение одно: отношение omega_b/omega_c зафиксировано, поэтому omega_c = 0.1200
автоматически даёт omega_b = 0.02237.

Контроль: тот же код на LCDM обязан дать Omega_m ~ 0.299, h ~ 0.690,
chi2 ~ 10.27. Не 0.3153 -- плановское Omega_m опирается ещё и на расстояние до
последнего рассеяния, которого здесь нет.

    python background_planck.py [m] [dc] [branch]
"""
import json
import math
import sys

import numpy as np
from scipy.optimize import brentq, minimize_scalar

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

C_KMS = 299792.458
RD = 147.09                 # Мпк, Planck 2018
WC = 0.1200                 # omega_c = Omega_c h^2
WB = 0.02237                # omega_b = Omega_b h^2
RATIO = WB / WC             # 0.186417
F_B = RATIO / (1.0 + RATIO)  # 0.157126
F_C = 1.0 / (1.0 + RATIO)    # 0.842874

OM_BOUNDS = (0.28, 0.36)


# ------------------------------------------------------------------ fit A
def fit_A(dm, dh, z, val, qty, cov):
    def chi2(A):
        out = []
        for zi, q in zip(z, qty):
            if q == "DM_over_rs":
                out.append(A * dm(zi))
            elif q == "DH_over_rs":
                out.append(A * dh(zi))
            else:
                out.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1.0 / 3.0))
        d = np.array(out) - val
        return float(d @ np.linalg.solve(cov, d))

    res = minimize_scalar(chi2, bounds=(20.0, 45.0), method="bounded",
                          options=dict(xatol=1e-10))
    return float(res.fun), float(res.x)


# ------------------------------------------------------------------ LCDM
def lcdm_eval(om_m, z, val, qty, cov):
    OR = 2.469e-5
    E = lambda zz: math.sqrt(om_m * (1 + zz) ** 3 + OR + (1 - om_m - OR))
    dm, dh = P.distances(E)
    c2, A = fit_A(dm, dh, z, val, qty, cov)
    h = C_KMS / (A * RD) / 100.0        # h = H0/100, а не H0 в км/с/Мпк
    wc = F_C * om_m * h * h
    return dict(om_m=om_m, chi2=c2, A=A, h=h, wc=wc,
                wb=F_B * om_m * h * h)


# ------------------------------------------------------------------ семья
def family_eval(om_m, m, dc, br, z, val, qty, cov):
    S.OPHI0 = 1.0 - om_m - S.OR0
    S.OB0 = F_B * om_m
    r = S.node(m, dc, br)
    c2, A = P.chi2_family(r, z, val, qty, cov)
    h = C_KMS / (A * RD) / 100.0        # h = H0/100, а не H0 в км/с/Мпк
    wc = r["om_c0"] * h * h
    return dict(om_m=om_m, chi2=c2, A=A, h=h, wc=wc,
                wb=r["om_b0"] * h * h, om_c0=r["om_c0"],
                om_b0=r["om_b0"], weff0=r["weff0"], R0=r["R0"])


def solve(label, fn):
    """Найти Omega_m, при котором omega_c = WC."""
    lo, hi = OM_BOUNDS
    flo = fn(lo)["wc"] - WC
    fhi = fn(hi)["wc"] - WC
    print(f"  [{label}] omega_c(Omega_m): "
          f"{lo:.2f}->{flo+WC:+.5f}   {hi:.2f}->{fhi+WC:+.5f}", flush=True)
    if flo * fhi > 0:
        print(f"  [{label}] ⛔ нет смены знака на {OM_BOUNDS}")
        return None
    return brentq(lambda x: fn(x)["wc"] - WC, lo, hi, xtol=1e-6, rtol=1e-10)


def main():
    m = float(sys.argv[1]) if len(sys.argv) > 1 else 0.9
    dc = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    br = sys.argv[3] if len(sys.argv) > 3 else "B"

    z, val, qty, cov = P.load_desi()

    print("=" * 70)
    print("КОНТРОЛЬ: LCDM, фон из Planck (omega_b, omega_c)")
    print("=" * 70)
    om_l = solve("LCDM", lambda x: lcdm_eval(x, z, val, qty, cov))
    res_l = lcdm_eval(om_l, z, val, qty, cov) if om_l else None
    if res_l:
        print(f"  Omega_m = {res_l['om_m']:.4f}   h = {res_l['h']:.4f}   "
              f"omega_c = {res_l['wc']:.5f}   omega_b = {res_l['wb']:.5f}")
        print(f"  chi2 = {res_l['chi2']:.4f}   (свободный BAO-фит: 10.2710)   "
              f"цена = {res_l['chi2']-10.271041:+.4f}")
        print(f"  ожидание: Omega_m ~ 0.299, h ~ 0.690, цена ~ 0")

    print()
    print("=" * 70)
    print(f"СЕМЬЯ dc={dc:g}, m={m:g}, ветвь {br}")
    print("=" * 70)
    om_f = solve("семья", lambda x: family_eval(x, m, dc, br, z, val, qty, cov))
    if not om_f:
        return
    res_f = family_eval(om_f, m, dc, br, z, val, qty, cov)
    print(f"  Omega_m = {res_f['om_m']:.4f}   h = {res_f['h']:.4f}   "
          f"omega_c = {res_f['wc']:.5f}   omega_b = {res_f['wb']:.5f}")
    print(f"  Omega_c(0) = {res_f['om_c0']:.5f}   "
          f"Omega_b(0) = {res_f['om_b0']:.5f}   "
          f"Omega_phi(0) = {1-res_f['om_m']-S.OR0:.5f}")
    print(f"  chi2 = {res_f['chi2']:.4f}   w_eff(0) = {res_f['weff0']:+.4f}   "
          f"R(0) = {res_f['R0']:.6f}")
    print(f"  цена Планка для BAO = {res_f['chi2']-8.897:+.3f} "
          f"(семья dc=0 при Omega_m=0.300: 8.897)")

    # профиль по массе при новой нормировке
    print()
    print("профиль по массе при плановской нормировке:")
    print(f"  {'m':>5} {'chi2':>8} {'dchi2':>8} {'h':>7} {'w_eff0':>8}")
    rows = []
    for mm in (0.6, 0.9, 1.2):
        try:
            r = family_eval(om_f, mm, dc, br, z, val, qty, cov)
        except Exception as e:
            print(f"  {mm:>5.2f}  ОШИБКА: {str(e)[:50]}")
            continue
        rows.append(r)
        print(f"  {mm:>5.2f} {r['chi2']:>8.3f} {r['chi2']-10.271041:>+8.3f} "
              f"{r['h']:>7.4f} {r['weff0']:>+8.4f}", flush=True)
    if rows:
        b = min(rows, key=lambda r: r["chi2"])
        print(f"  лучший: m = {b['om_m']:.2f}... m* = "
              f"{[0.6,0.9,1.2][rows.index(b)]:.2f}  chi2 = {b['chi2']:.3f}  "
              f"dchi2 к LCDM = {b['chi2']-10.271041:+.3f}")

    json.dump(dict(lcdm=res_l, family=res_f, profile=rows),
              open("/tmp/opencode/run/background_planck.json", "w"), indent=1)
    print("\nсохранено: /tmp/opencode/run/background_planck.json")


if __name__ == "__main__":
    main()
