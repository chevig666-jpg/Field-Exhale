"""Рост структур: fσ8 на фоне семьи и на ΛCDM.

Уравнение роста (GR, без канала -- т.е. строго для dc = 0):

    delta'' + (2 + dlnH/dN) delta' - 1.5 * Omega_m(a) * delta = 0

где ' = d/dN, N = ln a, Omega_m(a) = Om_m0 * a^-3 / E^2(a).
Начальные условия глубоко в материи: delta = a, delta' = a (растущая мода).

fσ8(z) = f(z) * sigma8_0 * D(z),  D(z) = delta(z)/delta(0),  f = delta'/delta.

sigma8_0 -- единственный свободный параметр, и он входит ЛИНЕЙНО, поэтому
подбирается аналитически (не оптимизатором):
    A = (P^T C^-1 y) / (P^T C^-1 P),   chi2 = y^T C^-1 y - (P^T C^-1 y)^2/(P^T C^-1 P).

Поправка на опорную космологию (Sagredo et al. 2018, ур. 29):
    fac(z) = [H d_A](z) / [H d_A]_ref(z),   предсказание делится на fac.

Самопроверка: ΛCDM с Om = 0.2975 обязан дать sigma8 ~ 0.8 и chi2 порядка
числа точек минус 1. Если даёт что-то дикое -- ошибка в уравнении или в fac.
"""
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import fsigma8_data as FD
import profile_m as P

C_KMS = 299792.458
OR_H2 = 2.469e-5


# ---------------------------------------------------------------- фон
def e_of_a_lcdm(om):
    def E(a):
        z = 1.0 / a - 1.0
        return math.sqrt(om * (1 + z) ** 3 + OR_H2 + (1 - om - OR_H2))
    return E


def e_of_a_family(r):
    """E(a) из узла солвера."""
    import solver as S
    sol, m = r["_sol"], r["m"]

    def E(a):
        u, x, rc = S.state_at(sol, a)
        E2 = S._derived(u, x, rc, a, m)[0]
        return math.sqrt(max(E2, 0.0))
    return E


def om_m_of_a(Efun, om_m0):
    def f(a):
        return om_m0 * a ** -3 / Efun(a) ** 2
    return f


# ---------------------------------------------------------------- рост
def growth(Efun, om_m0, a_start=1e-3, n=4000):
    """Возвращает сплайн D(a) и f(a)."""
    N = np.linspace(math.log(a_start), 0.0, n)
    a = np.exp(N)
    E = np.array([Efun(x) for x in a])
    # dlnE/dN численно по той же сетке
    dlnE = np.gradient(np.log(E), N)
    om = om_m0 * a ** -3 / E ** 2

    def rhs(NN, y):
        d, dp = y
        a_ = math.exp(NN)
        i = min(max(int((NN - N[0]) / (N[-1] - N[0]) * (n - 1)), 0), n - 1)
        return [dp, -(2.0 + dlnE[i]) * dp + 1.5 * om[i] * d]

    y0 = [a_start, a_start]
    sol = solve_ivp(rhs, (N[0], 0.0), y0, method="Radau", rtol=1e-10,
                    atol=1e-12, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)

    D = lambda aa: float(sol.sol(math.log(aa))[0]) / float(sol.sol(0.0)[0])
    f = lambda aa: (float(sol.sol(math.log(aa))[1]) /
                    float(sol.sol(math.log(aa))[0]))
    return D, f


# ---------------------------------------------------------------- расстояния для fac
def dm_dh(Efun, z):
    """D_M (в единицах c/H0) и D_H на красном смещении z."""
    n = 400
    zs = np.linspace(0.0, max(z, 1e-6) * 1.001 + 1e-6, n)
    inv = np.array([1.0 / Efun(1.0 / (1.0 + x)) for x in zs])
    sp = CubicSpline(zs, inv)
    dm = float(sp.antiderivative()(z) - sp.antiderivative()(0.0))
    dh = 1.0 / Efun(1.0 / (1.0 + z))
    return dm, dh


def fac(z, Efun, om_ref):
    """Поправка на опорную космологию точки (H d_A в единицах (c/H0)^2)."""
    Eref = e_of_a_lcdm(om_ref)
    dm_m, dh_m = dm_dh(Efun, z)
    dm_r, dh_r = dm_dh(Eref, z)
    return (dh_m * dm_m) / (dh_r * dm_r)


# ---------------------------------------------------------------- chi2
def chi2_fsigma8(Efun, om_m0, verbose=False):
    z, y, s, om_ref = FD.arrays()
    C = FD.cov()
    Ci = np.linalg.inv(C)

    D, f = growth(Efun, om_m0)

    Pv = np.empty(len(z))
    for i, (zi, oi) in enumerate(zip(z, om_ref)):
        # z = 0 невозможен для dm; у точек z >= 0.02
        Pv[i] = f(1.0 / (1.0 + zi)) * D(1.0 / (1.0 + zi)) / fac(zi, Efun, oi)

    Cy = Ci @ y
    A = float(Pv @ Cy / (Pv @ Ci @ Pv))
    chi2 = float(y @ Cy - (Pv @ Cy) ** 2 / (Pv @ Ci @ Pv))

    if verbose:
        pred = A * Pv
        sig = np.sqrt(np.diag(C))
        print(f"  sigma8_0 = {A:.4f}")
        print(f"  {'z':>7} {'f*s8 модель':>12} {'данные':>8} {'pull':>7}")
        for zi, p, v, si in zip(z, pred, y, sig):
            print(f"  {zi:>7.3f} {p:>12.4f} {v:>8.4f} {(p-v)/si:>+7.2f}")
    return chi2, A, len(y)


def main():
    print("=" * 66)
    print("КОНТРОЛЬ: LCDM")
    print("=" * 66)
    for om in (0.2975, 0.30):
        E = e_of_a_lcdm(om)
        c2, A, n = chi2_fsigma8(E, om)
        print(f"  Om={om:.4f}: chi2={c2:.3f} (dof {n-1})  sigma8={A:.4f}")

    if len(sys.argv) > 1:
        m = float(sys.argv[1])
        import solver as S
        r = S.node(m, 0.0, "B")
        print()
        print("=" * 66)
        print(f"СЕМЬЯ dc=0, m={m}")
        print("=" * 66)
        E = e_of_a_family(r)
        c2, A, n = chi2_fsigma8(E, 0.30, verbose=True)
        print(f"  chi2={c2:.3f} (dof {n-1})  sigma8={A:.4f}  "
              f"w_eff(0)={r['weff0']:+.4f}")


if __name__ == "__main__":
    main()
