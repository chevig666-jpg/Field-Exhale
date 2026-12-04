#!/usr/bin/env python3
"""
Модули 1-2 канона: фоновый солвер связанной системы + shooting по нормировке.

ЧТО СЧИТАЕТ
-----------
Плоская FRW, массивное каноническое скалярное поле V = 1/2 m^2 phi^2,
конформная связь только с тёмной материей, коэффициент dc:

    Q_c  = (dc/M_Pl) rho_c phidot          (ТМ -> поле при Q_c > 0)
    Q_phi = -Q_c                           (Бьянки по построению)
    rho_c' = -3 rho_c + Q_c
    phi'' + 3H phi' + V,phi = SRC * (dc/M_Pl) rho_c,   SRC = -1 (канон)

ПОЧЕМУ НЕ ПЕРЕМЕННЫЕ (x, y) ИЗ ЖУРНАЛА
--------------------------------------
В журнале система пишется через y = sqrt(V)/(sqrt3 M_Pl H) с lambda = -2/u.
Это работает, пока поле не проходит через ноль: при phi -> 0 lambda -> inf,
а член lambda*x*y меняет знак скачком. Отсюда в журнале "ier=5" и
"фазозависимость" на узлах m >= 2.25.

Хуже: y (и z = m/(sqrt6 H)) несут АБСОЛЮТНУЮ нормировку H, и если
интегрировать их как независимые переменные, то m/H0 перестаёт быть тем,
чем задано: при dc = 0.1 узел "m/H0 = 1.5" на деле оказывался m/H0 = 1.61.
Проверено числом, это была реальная ошибка нормировки.

Поэтому здесь H не интегрируется вообще -- он берётся из фридмановского
ограничения. Состояние: (u, x, ln rc), где rc = rho_c/(3 M_Pl^2 H0^2).
Логарифм -- чтобы решатель не требовал абсолютной точности 1e-14 от величины
порядка 1e15: это была вторая причина медленности.

    Er  = Or0 a^-4                        (излучение)
    Eb  = Ob0 a^-3                        (барионы)
    E2  = (Er + Eb + rc + m^2 u^2 / 6) / (1 - x^2)
    y2  = m^2 u^2 / (6 E2)                (потенциальная доля поля)
    Om_r = Er/E2,  Om_b = Eb/E2,  Om_c = rc/E2
    w_eff = Om_r/3 + x^2 - y2

    u'  = sqrt6 x
    x'  = -3x + (3/2) x (1+w_eff) - m^2 u / (sqrt6 E2) + SRC*(sqrt6/2) dc Om_c
    (ln rc)' = -3 + sqrt6 dc x

Три уравнения, все гладкие, m/H0 -- ровно то, что задано.

КОНТРОЛЬ БЬЯНКИ
---------------
R = -(dln E2/dN)/(1+w_eff) равно 3.000000, когда уравнения компонент
согласованы с Бьянки, и уходит с тройки при --oneway (баг шага 1).
E2 дифференцируется прямо по фридмановскому ограничению, поэтому проверка
не зависит от того, как записана система. Считается на каждом прогоне.

ПРО ЗНАК SRC
------------
SRC=-1 -- уравнение в том виде, как оно записано в журнале (2а, стр.31):
          поле скатывается вниз, x<0, набирает КИНЕТИЧЕСКУЮ энергию.
SRC=+1 -- зеркальная модель: поле ПОЛЗЁТ ВВЕРХ, набирает ПОТЕНЦИАЛЬНУЮ
          энергию -- ровно та картина, которую описывает v3.

Числа Р-2 для dc!=0 воспроизводятся при SRC=-1 (канон), но с dc
ПРОТИВОПОЛОЖНОГО знака: их метка "dc=+0.1" отвечает каноническому dc=-0.1.
Причина -- инвариантность (u, x, dc) -> (-u, -x, -dc). SRC=+1 даёт похожие
числа, но нарушает Бьянки (R(0)=3.08), поэтому отброшен: это не объяснение.

ЗАПУСК
-------
    python solver.py --selftest
    python solver.py --m 1.5 --dc 0.1 --branch B
    python solver.py --m 1.5 --dc 0.1 --branch A --flip --table
    python solver.py --m 1.5 --dc 0.1 --branch B --json
"""

from __future__ import annotations

import argparse
import json
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

SQ6 = math.sqrt(6.0)

# --- физические входы, заморожены (KANON.md, раздел 4.1) -------------------
OR0 = 9.15e-5      # Omega_gamma0 (T_cmb = 2.7255 K)
OB0 = 0.05         # Omega_b0
OPHI0 = 0.70       # нормировка: Omega_phi(0)
AI = 1e-5          # старт по масштабному фактору (глубокая радиационная эра)
SRC = -1.0         # знак источника в уравнении поля (канон = минус)


# ---------------------------------------------------------------- уравнения
def _derived(u, x, rc, a, m):
    """E2, y2, доли плотности, w_eff -- всё алгебраически, из ограничения."""
    Er = OR0 * a ** -4
    Eb = OB0 * a ** -3
    E2 = (Er + Eb + rc + m * m * u * u / 6.0) / (1.0 - x * x)
    y2 = m * m * u * u / (6.0 * E2)
    Or, Ob, Oc = Er / E2, Eb / E2, rc / E2
    we = Or / 3.0 + x * x - y2
    return E2, y2, Or, Ob, Oc, we


def _rhs(N, s, m, dc, oneway, src):
    u, x, ls = s
    a = math.exp(N)
    rc = math.exp(ls)
    E2, y2, Or, Ob, Oc, we = _derived(u, x, rc, a, m)

    du = SQ6 * x
    dx = -3.0 * x + 1.5 * x * (1.0 + we) - m * m * u / (SQ6 * E2)
    if not oneway:
        dx += src * 0.5 * SQ6 * dc * Oc
    dls = -3.0 + SQ6 * dc * x          # d ln(rho_c)/dN
    return (du, dx, dls)


def _leak(N, s, m, dc, oneway, src):
    """R = -(dln E^2/dN)/(1+w_eff). Канон даёт ровно 3.

    E^2 берётся из фридмановского ограничения и дифференцируется по N; если
    уравнения компонент согласованы с Бьянки, производная обязана равняться
    -3(1+w_eff)E^2. Расхождение -- утечка энергии.
    """
    u, x, ls = s
    a = math.exp(N)
    rc = math.exp(ls)
    Er, Eb = OR0 * a ** -4, OB0 * a ** -3
    Den = 1.0 - x * x
    Num = Er + Eb + rc + m * m * u * u / 6.0
    E2 = Num / Den
    _, y2, Or, Ob, Oc, we = _derived(u, x, rc, a, m)
    du, dx, dls = _rhs(N, s, m, dc, oneway, src)

    dNum = -4.0 * Er - 3.0 * Eb + rc * dls + m * m * u * du / 3.0
    dDen = -2.0 * x * dx
    dE2 = (dNum * Den - Num * dDen) / (Den * Den)
    return -dE2 / ((1.0 + we) * E2)


# ---------------------------------------------------------------- интегрирование
def integrate(m, dc, ui, ai=AI, oneway=False, src=SRC,
              rtol=1e-11, atol=1e-14, frac_b=None):
    """Один прогон от a=ai (поле заморожено) до a=1."""
    if frac_b is None:
        frac_b = OB0 / (1.0 - OPHI0)
    Eb_i = OB0 * ai ** -3
    rc_i = Eb_i * (1.0 - frac_b) / frac_b      # задаёт Omega_b/Omega_m на старте
    s0 = (ui, 0.0, math.log(rc_i))

    sol = solve_ivp(_rhs, (math.log(ai), 0.0), s0, method="Radau",
                    args=(m, dc, oneway, src), rtol=rtol,
                    atol=[atol, atol, 1e-10],
                    dense_output=True)
    if not sol.success:
        raise RuntimeError(f"интегратор: {sol.message}")
    return sol


def state_at(sol, a):
    u, x, ls = sol.sol(math.log(a))
    return u, x, math.exp(ls)


def om_phi(sol, a=1.0, m=1.0):
    u, x, rc = state_at(sol, a)
    E2, y2, Or, Ob, Oc, we = _derived(u, x, rc, a, m)
    return x * x + y2


# ---------------------------------------------------------------- shooting
def _scan(f, lo, hi, step):
    grid = np.arange(lo, hi, step)
    vals = []
    for A in grid:
        try:
            vals.append(f(A))
        except RuntimeError:
            vals.append(np.nan)
    vals = np.asarray(vals)
    return [(grid[i], grid[i + 1]) for i in range(len(grid) - 1)
            if np.isfinite(vals[i]) and np.isfinite(vals[i + 1])
            and vals[i] * vals[i + 1] < 0]


def shoot(m, dc, sign=+1, ai=AI, oneway=False, src=SRC, frac_b=None, guess=None):
    """Найти |phi_i| такое, что Omega_phi(0) = OPHI0. sign задаёт ветвь."""
    f = lambda A: om_phi(integrate(m, dc, sign * A, ai, oneway, src, frac_b=frac_b),
                         1.0, m) - OPHI0

    if guess is not None:
        for w in (0.02, 0.05, 0.1, 0.2, 0.4, 0.8):
            lo, hi = max(1e-4, guess - w), guess + w
            try:
                if f(lo) * f(hi) < 0:
                    return sign * brentq(f, lo, hi, xtol=1e-12, rtol=1e-13), 1
            except RuntimeError:
                pass

    br = (_scan(f, 0.02, 0.6, 0.05) + _scan(f, 0.6, 2.6, 0.2)
          + _scan(f, 2.6, 9.0, 0.4))
    if not br:
        br = (_scan(f, 0.02, 0.6, 0.02) + _scan(f, 0.6, 2.6, 0.05)
              + _scan(f, 2.6, 9.0, 0.1))
    if not br:
        raise RuntimeError(f"нет брекета: m={m}, dc={dc}, sign={sign:+d}, src={src:+g}")

    roots = []
    for lo, hi in br:
        try:
            roots.append(brentq(f, lo, hi, xtol=1e-12, rtol=1e-13, maxiter=200))
        except Exception:
            pass
    if not roots:
        raise RuntimeError("brentq не сошёлся")
    return sign * roots[0], len(roots)


# ---------------------------------------------------------------- диагностика
def diagnostics(sol, m, dc, n=400, ai=AI):
    N = np.linspace(math.log(ai), 0.0, n)
    S = sol.sol(N)
    u, x, ls = S
    rc = np.exp(ls)
    Er = OR0 * np.exp(-4.0 * N)
    Eb = OB0 * np.exp(-3.0 * N)
    E2 = (Er + Eb + rc + m * m * u * u / 6.0) / (1.0 - x * x)
    y2 = m * m * u * u / (6.0 * E2)
    Or, Ob, Oc = Er / E2, Eb / E2, rc / E2
    we = Or / 3.0 + x * x - y2
    total = Or + Ob + Oc + x * x + y2
    return dict(N=N, u=u, x=x, y=np.sqrt(np.maximum(y2, 0.0)),
                Or=Or, Ob=Ob, Oc=Oc, weff=we, total=total,
                E=np.sqrt(np.maximum(E2, 0.0)))


def node(m, dc, branch="B", ai=AI, oneway=False, src=SRC, guess=None):
    sign = +1 if branch.upper() == "B" else -1
    frac_b = OB0 / (1.0 - OPHI0)
    for _ in range(6):
        ui, nroots = shoot(m, dc, sign, ai, oneway, src, frac_b, guess)
        sol = integrate(m, dc, ui, ai, oneway, src, frac_b=frac_b)
        Ob0 = _derived(*state_at(sol, 1.0), 1.0, m)[3]
        if abs(Ob0 - OB0) < 1e-11:
            break
        frac_b *= OB0 / Ob0
        guess = abs(ui)

    d = diagnostics(sol, m, dc, ai=ai)
    u0, x0, rc0 = state_at(sol, 1.0)
    E2, y2, Or0, Ob0_, Oc0, we0 = _derived(u0, x0, rc0, 1.0, m)
    R = [_leak(N, sol.sol(N), m, dc, oneway, src) for N in d["N"]]
    return dict(
        m=m, dc=dc, branch=branch.upper(), oneway=oneway, ai=ai, src=src,
        phi_i=ui, phi_0=u0, frac_b=frac_b,
        x0_sqrt6=SQ6 * x0,            # конвенция журнала
        x0=x0,
        weff0=float(we0),
        om_phi0=float(x0 * x0 + y2),
        om_c0=float(Oc0), om_b0=float(Ob0_), om_r0=float(Or0),
        E0=float(math.sqrt(E2)),
        closure_drift=float(np.max(np.abs(d["total"] - 1.0))),
        R0=float(R[-1]), R_min=float(np.min(R)), R_max=float(np.max(R)),
        roots=nroots, _sol=sol, _diag=d,
    )


def report(r, table=False):
    tag = "ОДНОНАПРАВЛЕННАЯ (баг шага 1)" if r["oneway"] else "канон"
    if r["src"] > 0:
        tag += ", зеркальный знак источника"
    print(f"  m/H0={r['m']:<5g} dc={r['dc']:<5g} ветвь {r['branch']}  [{tag}]")
    print(f"    phi_i/M_Pl = {r['phi_i']:+.6f}   phi_0/M_Pl = {r['phi_0']:+.6f}")
    print(f"    x0 = {r['x0']:+.6f}   (в конвенции журнала sqrt6*x0 = {r['x0_sqrt6']:+.6f})")
    print(f"    w_eff(0) = {r['weff0']:+.6f}   E(0) = {r['E0']:.9f}")
    print(f"    Omega_phi(0) = {r['om_phi0']:.9f}   Omega_c(0) = {r['om_c0']:.6f}   "
          f"Omega_b(0) = {r['om_b0']:.6f}")
    print(f"    замыкание: max|Sum(Omega)-1| = {r['closure_drift']:.2e}")
    print(f"    R(0) = {r['R0']:.6f}   R по треку: [{r['R_min']:.6f}, {r['R_max']:.6f}]")
    print(f"    корней нормировки найдено: {r['roots']}")

    if table:
        print("\n      a        z        u        x        y     w_eff   Omega_phi      E(a)")
        for a in (1e-4, 1e-3, 1e-2, 0.1, 0.3, 0.5, 0.8, 1.0):
            u, x, rc = state_at(r["_sol"], a)
            E2, y2, Or, Ob, Oc, we = _derived(u, x, rc, a, r["m"])
            print(f"    {a:<8.4g} {1/a-1:<8.3g} {u:+8.4f} {x:+8.4f} {math.sqrt(y2):8.4f} "
                  f"{we:+8.4f} {x*x+y2:9.5f} {math.sqrt(E2):9.5f}")
        print()


# ---------------------------------------------------------------- приёмка
ANCHORS_D0 = [
    # m/H0,  phi_i,  phi_0,  x0(=sqrt6 x),  w_eff(0)
    (0.5,  4.21, 4.06, -0.28, -0.675),
    (0.95, 2.37, 2.09, -0.52, -0.609),
    (1.0,  2.27, 1.97, -0.55, -0.599),
    (1.11, 2.09, 1.76, -0.61, -0.576),
    (1.18, 2.00, 1.65, -0.65, -0.560),
    (1.5,  1.71, 1.25, -0.82, -0.475),
    (2.0,  1.50, 0.87, -1.08, -0.309),
    (2.1,  1.47, 0.81, -1.13, -0.272),
]

ANCHORS_D01 = [
    # m/H0, ветвь, phi_i, phi_0, x0, w_eff(0)
    (1.5, "B", +0.461, +1.273, -0.744, -0.5153),
    (1.5, "A", -2.940, -1.229, +0.896, -0.4327),
    (2.0, "B", +0.260, +0.890, -1.016, -0.3563),
    (2.0, "A", -2.713, -0.849, +1.148, -0.2610),
]


def selftest():
    print("=" * 84)
    print("ПРИЁМОЧНАЯ БАТАРЕЯ  (эталоны -- hystory.md, шаги Р-1 и Р-2)")
    print("=" * 84)

    print("\n[1] dc = 0, восемь узлов Р-1")
    print(f"  {'m':>5} {'phi_i':>9} {'эт.':>6} {'phi_0':>9} {'эт.':>6} "
          f"{'x0':>8} {'эт.':>6} {'w_eff':>9} {'эт.':>7} {'R(0)':>9}")
    worst, g = 0.0, None
    for m, pi, p0, x0, we in ANCHORS_D0:
        r = node(m, 0.0, "B", guess=g)
        g = abs(r["phi_i"])
        worst = max(worst, abs(r["weff0"] - we))
        print(f"  {m:>5} {r['phi_i']:>+9.4f} {pi:>6.2f} {r['phi_0']:>+9.4f} {p0:>6.2f} "
              f"{r['x0_sqrt6']:>+8.4f} {x0:>+6.2f} {r['weff0']:>+9.4f} {we:>+7.3f} "
              f"{r['R0']:>9.6f}")
    print(f"  худшее |dw_eff| = {worst:.4f}")

    print("\n[2] dc = 0.1, узлы Р-2: какой знак источника их воспроизводит?")
    print(f"  {'m':>4} {'вет':>4} | {'эталон':>8} | {'SRC=-1':>9} {'diff':>8} | "
          f"{'SRC=+1':>9} {'diff':>8}")
    for m, br, pi, p0, x0, we in ANCHORS_D01:
        rm = node(m, 0.1, br, src=-1.0, guess=abs(pi))
        rp = node(m, 0.1, br, src=+1.0, guess=abs(pi))
        print(f"  {m:>4} {br:>4} | {we:>+8.4f} | {rm['weff0']:>+9.4f} "
              f"{abs(rm['weff0']-we):>8.4f} | {rp['weff0']:>+9.4f} {abs(rp['weff0']-we):>8.4f}")

    print("\n[3] однонаправленная связь -- регрессия на баг шага 1")
    print(f"  {'m':>5} {'w_eff B':>9} {'эт.B':>8} {'w_eff A':>9} {'эт.A':>8} {'R(0)':>8} {'эт.R':>7}")
    for m, wb, wa, rr in [(1.5, -0.4785, -0.4718, 3.10), (2.0, -0.3163, -0.3017, 2.94)]:
        rb = node(m, 0.1, "B", oneway=True)
        ra = node(m, 0.1, "A", oneway=True)
        print(f"  {m:>5} {rb['weff0']:>+9.4f} {wb:>+8.4f} {ra['weff0']:>+9.4f} {wa:>+8.4f} "
              f"{rb['R0']:>8.4f} {rr:>7.2f}")

    print("\n[4] сходимость: толерантность и точка старта (m=1.5, dc=0.1, B)")
    base = node(1.5, 0.1, "B", src=-1.0, guess=2.8)
    print(f"  база: phi_i={base['phi_i']:+.6f}  w_eff(0)={base['weff0']:+.8f}  "
          f"frac_b={base['frac_b']:.8f}")
    for rt in (1e-9, 1e-10, 1e-12):
        sol = integrate(1.5, 0.1, base["phi_i"], AI, False, -1.0, rtol=rt,
                        frac_b=base["frac_b"])
        w = _derived(*state_at(sol, 1.0), 1.0, 1.5)[5]
        print(f"  rtol={rt:.0e}: w_eff(0)={w:+.8f}  (сдвиг {abs(w-base['weff0']):.1e})")
    for ai in (1e-3, 1e-4, 1e-5, 1e-6):
        r = node(1.5, 0.1, "B", ai=ai, src=-1.0, guess=2.8)
        print(f"  a_i={ai:.0e}: w_eff(0)={r['weff0']:+.8f}  phi_i={r['phi_i']:+.6f}  "
              f"(сдвиг w_eff {abs(r['weff0']-base['weff0']):.1e}, "
              f"сдвиг phi_i {abs(r['phi_i']-base['phi_i']):.1e})")


def main():
    p = argparse.ArgumentParser(description="Фоновый солвер связанной системы (модули 1-2)")
    p.add_argument("--m", type=float, help="масса поля в единицах H0")
    p.add_argument("--dc", type=float, default=0.0, help="коэффициент связи delta_c")
    p.add_argument("--branch", default="B", choices=["A", "B", "a", "b"])
    p.add_argument("--ai", type=float, default=AI)
    p.add_argument("--oneway", action="store_true", help="баг шага 1 (диагностика)")
    p.add_argument("--flip", action="store_true",
                   help="зеркальный знак источника (SRC=+1): поле ползёт вверх")
    p.add_argument("--table", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--selftest", action="store_true")
    args = p.parse_args()

    if args.selftest:
        selftest()
        return
    if args.m is None:
        p.error("нужен --m (или --selftest)")

    r = node(args.m, args.dc, args.branch, args.ai, args.oneway,
             +1.0 if args.flip else SRC)
    if args.json:
        print(json.dumps({k: v for k, v in r.items() if not k.startswith("_")},
                         indent=2, ensure_ascii=False))
    else:
        report(r, args.table)


if __name__ == "__main__":
    main()
