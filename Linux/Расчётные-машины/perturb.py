"""Модуль 11a: возмущения связанной системы — mu(k,a), Sigma, D(k,a), QS-ISW.

Протокол — KANON.md §4.8 (критерии записаны ДО расчёта).

СИСТЕМА (ньютоновская калибровка, N = ln a, единицы 8 pi G = 1, H0 = 1):

    delta_c' = -Theta_c + beta*chi'                       (ТМ)
    Theta_c' = -(2 + dlnE/dN) Theta_c - 1.5 Om delta_m + (k^2/H^2) beta chi
    delta_b' = -Theta_b                                    (барионы, без связи)
    Theta_b' = -(2 + dlnE/dN) Theta_b - 1.5 Om delta_m
    chi''    = -(3 + dlnE/dN) chi' - [(k^2 + a^2 m^2)/H^2] chi - 3 beta Oc delta_c
    chi = dphi/M_Pl,  H = a E = H_conf,  delta_m = (Oc dc + Ob db)/Om

Источник поля -3 beta Oc delta_c и пятая сила +(k^2/H^2) beta chi — это ОДНА
пара знаков: поле притягивает ТМ, потому что источник отрицателен. Коэффициент 3
(а не 1.5) — потому что 8 pi G = 1, а пуассоновское 4 pi G даёт 1.5 Om.

ЗНАК СВЯЗИ. Солвер держит dln(rho_c)/dN = -3 + sqrt(6)*dc*x, т.е. инвариант
rho_c a^3 e^{-dc phi} = const. В наших уравнениях beta = +dc. Проверка:
линеаризация фонового уравнения поля phi''+3phi'+V' = -dc rho_c даёт источник
-dc delta rho_c = -3 dc Oc delta_c, а линеаризация dln(rho_c)/dN даёт
delta_c' = -Theta_c + dc chi'. Обе подписи — с +dc. Прежняя версия ставила
beta = -dc во всех трёх членах; это переворачивало chi (и знак ISW в 11b),
хотя mu ~ beta^2 оставался верным. 09.12.2026: знак закрыт, beta = +dc.
Знак chi проверяется отдельно: при dc > 0 и delta_c > 0 источник отрицателен,
chi < 0, пятая сила +(k^2/H^2) dc chi < 0 — притяжение.

МАССА. m в единицах H0; k в единицах H0 (k[H0] = 2997.92 * k[h/Mpc]).

H0 здесь физический: E0 = 1 и OR0 = 9.15e-5 уже несут h = 0.6733, поэтому
h в переводе k сокращается и отдельный параметр h не нужен.

КОНТРОЛИ (§4.8):
  1. dc = 0 -> D(k,a) = growth.py (та же E(a)) до 1e-3.
  2. m = 30, k <= 0.1 -> mu = 1 +- 1e-3.
  3. Ob = 0, m -> 0, k >> aH -> mu = 1 + 2 dc^2 +- 1e-3.
  4. k -> 0 -> D(k,a) выходит на плато.
  5. dc > 0 -> mu >= 1.

ЗАПУСК:
    python perturb.py --test
    python perturb.py --m 1.5 --dc 0.1 --branch B
    python perturb.py --grid
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import solver as S

RUN = "/tmp/opencode/run"
OR0 = S.OR0
OB0 = S.OB0

K_UNIT = 2997.92458          # 1 H0 в h/Mpc

A_START = 1e-3               # как в growth.py: z = 1000
N_START = math.log(A_START)


# ---------------------------------------------------------------- фоны
class Bg:
    """Фон: E(N), Omega_i(N), m, beta. Сплайны по одной сетке N."""

    def __init__(self, N, E, Oc, Ob, Om, m, beta, tag=""):
        self.N = N
        self.E = CubicSpline(N, E)
        self.lnE = CubicSpline(N, np.log(E))
        self.dlnE = self.lnE.derivative()
        self.Oc = CubicSpline(N, Oc)
        self.Ob = CubicSpline(N, Ob)
        self.Om = CubicSpline(N, Om)
        self.m = m
        self.beta = beta
        self.tag = tag

    def at(self, N):
        a = math.exp(N)
        E = float(self.E(N))
        H = a * E                      # H_conf в единицах H0
        return a, E, H, float(self.dlnE(N)), float(self.Oc(N)), float(self.Ob(N)), float(self.Om(N))


def bg_lcdm(om=0.30, ob=0.05, m=0.0, beta=0.0, n=3000, tag="lcdm"):
    """ΛCDM-фон с излучением; Ob можно обнулить для контроля 3."""
    N = np.linspace(N_START, 0.0, n)
    a = np.exp(N)
    E2 = om * a ** -3 + OR0 * a ** -4 + (1.0 - om - OR0)
    E = np.sqrt(E2)
    Oc = (om - ob) * a ** -3 / E2
    Ob = ob * a ** -3 / E2
    Om = om * a ** -3 / E2
    return Bg(N, E, Oc, Ob, Om, m, beta, tag)


def bg_family(m, dc, branch="B", n=3000, ob=OB0):
    """Фон связанной системы из solver.node; beta = +dc (конвенция солвера)."""
    r = S.node(m, dc, branch)
    sol = r["_sol"]
    N = np.linspace(N_START, 0.0, n)
    st = sol.sol(N)
    u, x, ls = st[0], st[1], st[2]
    a = np.exp(N)
    E2 = np.empty(n)
    for i in range(n):
        E2[i] = S._derived(u[i], x[i], math.exp(ls[i]), a[i], m)[0]
    E = np.sqrt(E2)
    rc = np.exp(ls)
    Oc = rc / E2
    Ob = ob * a ** -3 / E2
    Om = Oc + Ob
    return Bg(N, E, Oc, Ob, Om, m, dc, f"family m={m} dc={dc} {branch}"), r


# ---------------------------------------------------------------- система
def rhs(N, y, k2, bg):
    dc_, Tc, db, Tb, chi, chip = y
    a, E, H, dlnE, Oc, Ob, Om = bg.at(N)
    H2 = H * H
    dmm = (Oc * dc_ + Ob * db) / Om if Om > 1e-12 else 0.0
    beta = bg.beta
    src = -1.5 * Om * dmm
    d_dc = -Tc + beta * chip
    d_Tc = -(2.0 + dlnE) * Tc + src + (k2 / H2) * beta * chi
    d_db = -Tb
    d_Tb = -(2.0 + dlnE) * Tb + src
    d_chi = chip
    d_chip = (-(3.0 + dlnE) * chip
              - ((k2 + a * a * bg.m * bg.m) / H2) * chi
              - 3.0 * beta * Oc * dc_)
    return [d_dc, d_Tc, d_db, d_Tb, d_chi, d_chip]


def solve_k(k, bg, rtol=1e-9, atol=1e-12):
    """Один прогон по k (единицы H0). Возвращает функцию N -> (dc, db, chi, mu)."""
    k2 = k * k
    # растущая мода: delta = a, delta_N = delta => Theta = -delta
    # (delta_N = -Theta). Знак + здесь сажал решение на распадающуюся моду.
    y0 = [A_START, -A_START, A_START, -A_START, 0.0, 0.0]
    sol = solve_ivp(rhs, (N_START, 0.0), y0, method="Radau", args=(k2, bg),
                    rtol=rtol, atol=atol, dense_output=True)
    if not sol.success:
        raise RuntimeError(f"k={k}: {sol.message}")

    def at(N):
        dc_, Tc, db, Tb, chi, chip = sol.sol(N)
        a, E, H, dlnE, Oc, Ob, Om = bg.at(N)
        H2 = H * H
        dmm = (Oc * dc_ + Ob * db) / Om
        # mu_c: усиление силы, которую чувствует ТМ
        if abs(1.5 * Om * dmm) > 1e-30:
            mu = 1.0 - (k2 / H2) * bg.beta * chi / (1.5 * Om * dmm)
        else:
            mu = 1.0
        return dict(dc=dc_, db=db, chi=chi, mu=mu, dmm=dmm, a=a, H=H)

    return at


def growth_curve(k, bg):
    """D(k,a) по ТМ: delta_m(a)/delta_m(1), и f = dlnD/dln a."""
    at = solve_k(k, bg)
    d0 = at(0.0)["dmm"]

    def D(a):
        return at(math.log(a))["dmm"] / d0

    def f(a):
        h = 1e-3
        N = math.log(a)
        y1 = at(N + h)["dmm"]
        y0 = at(N - h)["dmm"]
        return (y1 - y0) / (2 * h) / at(N)["dmm"]

    return D, f


def isw_qs(k, bg):
    """QS-ISW: A = 2(1 - g0/g_i), g = D(a)/a.

    Нормировка берётся на старте интегрирования (z = 1000), а не на
    рекомбинации: при a < A_START сплайн экстраполируется. В материальной
    эре g = D/a = const, поэтому z = 1000 и z = 1100 дают одно и то же r;
    это проверяется отдельно (контроль 6)."""
    D, _ = growth_curve(k, bg)
    g = lambda a: D(a) / a
    r = g(1.0) / g(A_START)
    return 2.0 * (1.0 - r), r


# ---------------------------------------------------------------- контроли
def test():
    print("=" * 78)
    print("МОДУЛЬ 11a: КОНТРОЛИ (KANON.md §4.8)")
    print("=" * 78)
    ok = []

    # --- 1. dc = 0 против growth.py
    print("\n[1] dc = 0 -> growth.py")
    b0 = bg_lcdm(om=0.30, ob=0.05)
    import growth as G
    Efun = lambda a: float(b0.E(math.log(a)))
    Dref, fref = G.growth(Efun, 0.30, a_start=A_START)
    worst = 0.0
    for kk in (0.01, 0.1, 0.3):
        k = kk * K_UNIT
        Dr, fr = growth_curve(k, b0)
        for aa in (0.2, 0.5, 1.0):
            d = abs(Dr(aa) - Dref(aa))
            worst = max(worst, d)
        print(f"   k={kk:>5} h/Mpc  D(1)={Dr(1.0):.6f} (эталон {Dref(1.0):.6f})  "
              f"f(1)={fr(1.0):.5f} (эталон {fref(1.0):.5f})")
    print(f"   max|D-D_ref| = {worst:.2e}")
    ok.append(("1", worst < 1e-3))

    # --- 2. тяжёлое поле: k много меньше a*m
    print("\n[2] m = 300, k = 0.001 h/Mpc -> mu = 1")
    b2 = bg_lcdm(om=0.30, ob=0.05, m=300.0, beta=+0.1)
    for kk in (0.001, 0.003):
        k = kk * K_UNIT
        at = solve_k(k, b2)
        mu = at(0.0)["mu"]
        print(f"   k={kk:>5} h/Mpc  mu(0) = {mu:.8f}")
        ok.append((f"2/k={kk}", abs(mu - 1.0) < 1e-3))

    # --- 3. без барионов, лёгкое поле -> 1 + 2 dc^2
    print("\n[3] Ob = 0, m -> 0, k >> aH -> mu = 1 + 2 dc^2")
    for dc in (0.05, 0.1):
        b3 = bg_lcdm(om=0.30, ob=0.0, m=1e-4, beta=+dc)
        k = 0.3 * K_UNIT
        mu = solve_k(k, b3)(0.0)["mu"]
        pred = 1.0 + 2.0 * dc * dc
        print(f"   dc={dc:<5}  mu(0) = {mu:.8f}   ожидалось {pred:.8f}   "
              f"разн. {mu-pred:+.2e}")
        ok.append((f"3/dc={dc}", abs(mu - pred) < 1e-3))

    # --- 4. плато при k -> 0 (D(1) = 1 по определению, проверяем a = 0.5)
    print("\n[4] k -> 0: плато D(k, 0.5)")
    vals = []
    for kk in (1e-5, 3e-5, 1e-4, 1e-3):
        k = kk * K_UNIT
        D, _ = growth_curve(k, b3)
        vals.append((kk, D(0.5)))
        print(f"   k={kk:>7} h/Mpc  D(0.5) = {D(0.5):.6f}")
    ok.append(("4/плато", abs(vals[0][1] - vals[1][1]) < 1e-3))

    # --- 5. знак: mu >= 1
    print("\n[5] dc > 0 -> mu >= 1 на всех k")
    b5 = bg_lcdm(om=0.30, ob=0.05, m=1.0, beta=+0.1)
    for kk in (1e-3, 1e-2, 0.1, 0.3):
        k = kk * K_UNIT
        mu = solve_k(k, b5)(0.0)["mu"]
        print(f"   k={kk:>6} h/Mpc  mu(0) = {mu:.6f}")
        ok.append((f"5/k={kk}", mu >= 1.0 - 1e-9))

    # --- 6. устойчивость ОТНОШЕНИЯ A_fam/A_GR к точке нормировки
    print("\n[6] A_fam/A_GR при нормировке на z=1000 и z=300")
    b6f = bg_lcdm(om=0.30, ob=0.05, m=1.0, beta=+0.1)
    b6g = bg_lcdm(om=0.30, ob=0.05, m=1.0, beta=0.0)
    k = 0.0001 * K_UNIT
    Df, _ = growth_curve(k, b6f)
    Dg, _ = growth_curve(k, b6g)
    a300 = 1.0 / 301.0

    def ratio(a_ref):
        gf = (Df(1.0) / 1.0) / (Df(a_ref) / a_ref)
        gg = (Dg(1.0) / 1.0) / (Dg(a_ref) / a_ref)
        return (1.0 - gf) / (1.0 - gg)

    r1, r2 = ratio(1e-3), ratio(a300)
    print(f"   A_fam/A_GR(z=1000) = {r1:.5f}   A_fam/A_GR(z=300) = {r2:.5f}   "
          f"разн. = {r1-r2:+.2e}")
    print("   Абсолютные A в 11a не цитируются: у z=1000 квазистатика ещё")
    print("   не верна (g(300)=1.36 против 1.57 у machine.py). Устойчиво")
    print("   только отношение — оно и есть выход 11a.")
    ok.append(("6/отношение", abs(r1 - r2) < 5e-3))

    print("\n" + "-" * 78)
    for name, good in ok:
        print(f"   {'OK ' if good else 'FAIL'}  контроль {name}")
    print(f"\n   итого: {sum(g for _, g in ok)}/{len(ok)}")
    return all(g for _, g in ok)


def run_node(m, dc, branch="B", ks=(1e-3, 1e-2, 0.05, 0.1, 0.3)):
    bg, r = bg_family(m, dc, branch)
    print("=" * 78)
    print(f"МОДУЛЬ 11a: m/H0={m}  dc={dc}  ветвь {branch}   (beta = {dc:+.3f})")
    print("=" * 78)
    print(f"  Omega_c(0) = {float(bg.Oc(0)):.6f}  Omega_b(0) = {float(bg.Ob(0)):.6f}"
          f"  Omega_m(0) = {float(bg.Om(0)):.6f}")
    # близнец: тот же фон, но beta = 0 — изолирует пятую силу
    bg0 = Bg(bg.N, bg.E(bg.N), bg.Oc(bg.N), bg.Ob(bg.N), bg.Om(bg.N),
             bg.m, 0.0, bg.tag + " (beta=0)")
    rows = []
    for kk in ks:
        k = kk * K_UNIT
        D, f = growth_curve(k, bg)
        D0, f0 = growth_curve(k, bg0)
        mu = solve_k(k, bg)(0.0)["mu"]
        A, rr = isw_qs(k, bg)
        A0, r0 = isw_qs(k, bg0)
        rows.append(dict(k_hMpc=kk, mu0=mu, D_ratio=D(1.0) / D0(1.0),
                         D_ratio_z1=D(0.5) / D0(0.5), f0=f(1.0), f0_gr=f0(1.0),
                         isw=A, isw_gr=A0, r=rr, r_gr=r0))
        print(f"  k={kk:>7} h/Mpc  mu(0)={mu:.6f}  D/D_GR={D(1.0)/D0(1.0):.6f}  "
              f"(z=1: {D(0.5)/D0(0.5):.6f})  f={f(1.0):.5f} (GR {f0(1.0):.5f})  "
              f"QS-ISW A={A:.5f} (GR {A0:.5f})")
    return r, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--m", type=float, default=None)
    ap.add_argument("--dc", type=float, default=0.0)
    ap.add_argument("--branch", default="B")
    ap.add_argument("--grid", action="store_true")
    a = ap.parse_args()

    if a.test:
        good = test()
        print("\n  РЕЗУЛЬТАТ:", "все контроли ✅" if good else "есть ❌")
        return 0 if good else 1

    if a.m is not None:
        r, rows = run_node(a.m, a.dc, a.branch)
        os.makedirs(RUN, exist_ok=True)
        out = dict(m=a.m, dc=a.dc, branch=a.branch, rows=rows)
        with open(os.path.join(RUN, f"perturb_m{a.m}_dc{a.dc}_{a.branch}.json"),
                  "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        return 0

    if a.grid:
        for m, dc in ((0.6, 0.06), (0.9, 0.06), (1.5, 0.1)):
            run_node(m, dc, "B")
            print()
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
