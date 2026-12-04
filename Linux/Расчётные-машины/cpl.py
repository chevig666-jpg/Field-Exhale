"""Модуль 5: CPL-проекция трека семьи и расстояние до эллипса (KANON §4.5).

Зачем. В §2.3 канона стояла таблица «CPL-расстояния трека до эллипса
DESI+CMB» (6,8σ для M = 1,68), снятая со старого фона. Здесь она заменяется
числом на каноническом солвере, и проверяется сам базис эллипса.

Что считается:

1. точный трек w_φ(a) = (x² − y²)/(x² + y²) из узла солвера — это w ПОЛЯ,
   а не полное w_eff = Ωr/3 + x² − y² (полное уходит в 0 в материальную эру
   и для CPL не годится);
2. CPL-проекция w(a) = w0 + wa(1−a) по МНК на a ∈ [0,3; 1] + остаток;
3. контроль: ΛCDM даёт ровно (−1, 0) с нулевым остатком;
4. расстояние до публикуемого эллипса DESI+CMB (Махаланобис, §2.3);
5. прямой фит CPL к 13 точкам DESI DR2 по (Ωm, w0, wa) с профилированием A;
   контроль при (−1, 0) → 10,271 / 0,2975 / 29,5246.

Запуск:

    python cpl.py                # ΛCDM-контроль + семья при двух нормах
    python cpl.py 0.9 0.0        # конкретный узел (m, dc), историческая норма

Без аргументов: семья δc = 0 при плановской нормировке (m = 0,60) и при
Ωm = 0,300 (m = 0,90) — видно, зависит ли CPL-точка от нормировки.
"""
from __future__ import annotations

import json
import math
import os
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

C_KMS = 299792.458
RD = 147.09
OR_H2 = 2.469e-5

# Публикуемый эллипс DESI+CMB, §2.3 канона
W0_ELL, W0_SIG = -0.752, 0.057
WA_ELL, WA_SIG = -0.86, 0.22
RHO = -0.975

A_LO, A_HI = 0.3, 1.0
NA = 141


# ------------------------------------------------------------------ трек
def w_phi_track(r):
    """w поля на сетке a: (x² − y²)/(x² + y²)."""
    sol, m = r["_sol"], r["m"]
    a = np.linspace(A_LO, A_HI, NA)
    w = np.empty_like(a)
    for i, av in enumerate(a):
        u, x, rc = S.state_at(sol, av)
        _, y2, *_ = S._derived(u, x, rc, av, m)
        den = x * x + y2
        w[i] = (x * x - y2) / den if den > 1e-12 else np.nan
    return a, w


def cpl_project(a, w):
    """МНК: w ≈ w0 + wa(1−a). Возвращает (w0, wa, rms)."""
    ok = np.isfinite(w)
    a, w = a[ok], w[ok]
    X = np.column_stack([np.ones_like(a), 1.0 - a])
    coef, *_ = np.linalg.lstsq(X, w, rcond=None)
    res = w - X @ coef
    return float(coef[0]), float(coef[1]), float(np.sqrt(np.mean(res ** 2)))


def mahalanobis(w0, wa):
    dx = (w0 - W0_ELL) / W0_SIG
    dy = (wa - WA_ELL) / WA_SIG
    d2 = (dx * dx + dy * dy - 2.0 * RHO * dx * dy) / (1.0 - RHO * RHO)
    return float(d2), float(math.sqrt(max(d2, 0.0)))


# ------------------------------------------------------- прямой фит CPL
def e2_cpl(z, om, w0, wa):
    """E² для CPL. Излучение — КОНСТАНТОЙ OR_H2, как в profile_m.chi2_lcdm
    и desi_dr2_check: иначе контроль ΛCDM не воспроизводит 10,27104
    (правильное (1+z)^4 даёт 10,2747 — разница 0,004, см. отчёт)."""
    de = 1.0 - om - OR_H2
    fac = (1.0 + z) ** (3.0 * (1.0 + w0 + wa)) * np.exp(-3.0 * wa * z / (1.0 + z))
    return om * (1.0 + z) ** 3 + OR_H2 + de * fac


def chi2_cpl(par, z, val, qty, cov):
    """χ² CPL с профилированным A. Расстояния — то же ядро, что в profile_m."""
    om, w0, wa = par
    if not (0.15 < om < 0.45) or not (-2.5 < w0 < 0.3) or not (-4.0 < wa < 2.0):
        return 1e9, 0.0
    Efun = lambda zz: np.sqrt(e2_cpl(np.asarray(zz, dtype=float), om, w0, wa))
    dm, dh = P.distances(Efun)

    out = []
    for zi, q in zip(z, qty):
        Zi = float(zi)
        dmv, dhv = float(dm(Zi)), float(dh(Zi))
        if q == "DM_over_rs":
            out.append(dmv)
        elif q == "DH_over_rs":
            out.append(dhv)
        else:
            out.append((Zi * dmv ** 2 * dhv) ** (1 / 3))
    base = np.array(out, dtype=float)

    def best_A(A):
        d = A * base - val
        return float(d @ np.linalg.solve(cov, d))

    r = minimize_scalar(best_A, bounds=(20.0, 45.0), method="bounded",
                        options=dict(xatol=1e-9))
    return float(r.fun), float(r.x)


def fit_cpl_at(om, z, val, qty, cov, starts=None):
    """Минимум по (w0, wa) при фиксированном Ωm."""
    if starts is None:
        starts = [(-1.0, 0.0), (-0.6, -1.0), (-0.3, -2.0), (-0.2, -2.8)]
    f = lambda p: chi2_cpl([om, p[0], p[1]], z, val, qty, cov)[0]
    best = None
    for s in starts:
        r = minimize(f, s, method="Nelder-Mead",
                     options=dict(xatol=1e-5, fatol=1e-7, maxiter=600))
        if best is None or r.fun < best.fun:
            best = r
    c2, A = chi2_cpl([om, best.x[0], best.x[1]], z, val, qty, cov)
    return float(best.x[0]), float(best.x[1]), float(c2), float(A)


def cpl_valley(z, val, qty, cov):
    """Минимум по (w0, wa) на сетке Ωm — долина, а не точка."""
    rows = []
    for om in (0.29, 0.30, 0.31, 0.32, 0.34, 0.36, 0.38, 0.40, 0.42):
        w0, wa, c2, A = fit_cpl_at(om, z, val, qty, cov)
        rows.append(dict(om=om, w0=w0, wa=wa, chi2=c2, A=A))
    return rows


# ------------------------------------------------------------------ main
def main():
    z, val, qty, cov = P.load_desi()

    print("=" * 78)
    print("КОНТРОЛЬ 1: CPL при (w0, wa) = (−1, 0) обязан дать ΛCDM 10,2710")
    print("=" * 78)
    c2, A = chi2_cpl([0.2975, -1.0, 0.0], z, val, qty, cov)
    ok1 = abs(c2 - 10.27104) < 1e-3 and abs(A - 29.5246) < 1e-2
    print(f"  chi2 = {c2:.5f}   A = {A:.4f}   "
          f"{'СОВПАЛО' if ok1 else '⛔ НЕ СОВПАЛО'}")

    print()
    print("=" * 78)
    print("КОНТРОЛЬ 2: базис эллипса — расстояние ΛCDM")
    print("=" * 78)
    d2, sg = mahalanobis(-1.0, 0.0)
    print(f"  ΛCDM (−1, 0) → Δχ² = {d2:.2f}, дистанция = {sg:.2f}σ "
          f"(в §2.3 заявлено 3,1σ)")

    print()
    print("=" * 78)
    print("CPL-ПРОЕКЦИЯ ТРЕКА (w поля, МНК на a ∈ [0,3; 1])")
    print("=" * 78)
    print(f"  {'узел':<24} {'w0':>8} {'wa':>8} {'w0+wa':>8} {'rms':>7} "
          f"{'Δχ²':>9} {'σ':>6}")

    cases = []
    if len(sys.argv) > 2:
        cases = [("заданный узел", float(sys.argv[1]), float(sys.argv[2]), None)]
    else:
        cases.append(("Planck δc=0 m=0.60", 0.60, 0.0, "planck"))
        cases.append(("Ωm=0.300 δc=0 m=0.90", 0.90, 0.0, (0.70, 0.05)))

    rows = []
    for label, m, dc, norm in cases:
        old = (S.OPHI0, S.OB0)
        try:
            if norm == "planck":
                om = 0.3075                     # §2.12, точка m = 0,60
                S.OPHI0 = 1.0 - om - S.OR0
                S.OB0 = 0.02237 / (0.6805 ** 2)
            elif norm is None:
                pass
            else:
                S.OPHI0, S.OB0 = norm
            r = S.node(m, dc, "B")
            a, w = w_phi_track(r)
            w0, wa, rms = cpl_project(a, w)
            d2_, sg_ = mahalanobis(w0, wa)
            print(f"  {label:<24} {w0:>8.4f} {wa:>8.4f} {w0+wa:>8.4f} "
                  f"{rms:>7.4f} {d2_:>9.2f} {sg_:>6.2f}")
            rows.append(dict(label=label, m=m, dc=dc, w0=w0, wa=wa, rms=rms,
                             d2=d2_, sigma=sg_, weff0=r["weff0"], R0=r["R0"]))
        finally:
            S.OPHI0, S.OB0 = old

    print()
    print("=" * 78)
    print("ПРЯМОЙ ФИТ CPL К DESI DR2: минимум по (w0, wa) при каждом Ωm")
    print("=" * 78)
    print(f"  {'Ωm':>5} {'w0':>8} {'wa':>8} {'w0+wa':>8} {'χ²':>9} {'A':>8}")
    valley = cpl_valley(z, val, qty, cov)
    for v in valley:
        print(f"  {v['om']:>5.2f} {v['w0']:>8.4f} {v['wa']:>8.4f} "
              f"{v['w0']+v['wa']:>8.4f} {v['chi2']:>9.3f} {v['A']:>8.4f}")
    b = min(valley, key=lambda v: v["chi2"])
    print(f"\n  лучший: Ωm = {b['om']:.2f}, w0 = {b['w0']:+.3f}, "
          f"wa = {b['wa']:+.3f}, χ² = {b['chi2']:.3f}")
    print(f"  к ΛCDM (10,271) при том же наборе: Δχ² = "
          f"{b['chi2'] - 10.27104:+.3f} за +2 параметра")
    print(f"  AIC: ΛCDM 14,27   CPL {b['chi2'] + 8:.2f}   "
          f"разница {b['chi2'] + 8 - 14.271:+.2f}")
    d2f, sgf = mahalanobis(b["w0"], b["wa"])
    print(f"  расстояние этой точки до эллипса §2.3: {sgf:.2f}σ")
    lo = min(v["chi2"] for v in valley)
    hi = max(v["chi2"] for v in valley)
    print(f"  разброс χ² по долине Ωm ∈ [0,29; 0,42]: {lo:.2f}…{hi:.2f} "
          f"→ долина {'' if hi - lo > 1 else 'узкая'}")

    out = dict(control_chi2=c2, control_A=A, lcdm_distance_sigma=sg,
               track=rows, valley=valley, best=b,
               best_sigma_to_ellipse=sgf)
    json.dump(out, open("/tmp/opencode/run/cpl.json", "w"), indent=1)
    print("\nсохранено: /tmp/opencode/run/cpl.json")


if __name__ == "__main__":
    main()
