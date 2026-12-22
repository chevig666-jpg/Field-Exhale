"""Фон и видимость для 11b: таблица из CAMB (запускать venv-питоном).

    /tmp/opencode/venv/bin/python cmb11b_bg.py --tag lcdm

Пишет /tmp/opencode/run/cmb_bg_<tag>.npz:
    z, a, H_conf [H0], tau [H0^-1], g [H0], opacity [H0],
    rho_c, rho_b, rho_g, rho_nu [3*Omega, H0=1],
    tau_reio, zstar, rstar, rdrag
"""
from __future__ import annotations
import argparse, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
if PARENT not in sys.path:
    sys.path.insert(0, PARENT)

RUN = os.path.abspath(os.path.join(HERE, "..", "..", "Данные-КМВ"))
H0_MPC = 100.0 / 299792.458  # H0 в Mpc^-1 при h=1


C_KMS = 299792.458


def build_family(tag="family_m09_dc006", m_bg=0.9, dc=0.06, branch="B",
                 m_pert=None, h=0.6733, ombh2=0.02237, omch2=None,
                 tau=0.054, neff=2.994, om=0.3002, ai=None, *, early=False):
    """Семейный фон §2.13: H(a) и rho_c(a) из solver.node.

    CAMB даёт только рекомбинацию (opacity, x_e, z*, r*, rdrag) при
    omega_b, omega_c(rec) и nnu = neff. Расширение, tau(a), eta(a) и g(a)
    пересчитываются на семейном H(a). Плотности — в единицах 8piG=1,
    H0=1 (как в cmb11b.py): rho_i = 3*Omega_i*a^-n, rho_c = 3*rc_solver.
    """
    import camb
    import solver as S

    if early:
        if ai != 1e-8 or not tag.endswith("_early_20261222"):
            raise ValueError("use ai=1e-8 and a new _early_20261222 tag")
        path = os.path.join(RUN, f"cmb_bg_{tag}.npz")
        if os.path.exists(path):
            raise FileExistsError(path)
    if m_pert is None:
        m_pert = m_bg
    if ai is None:
        ai = S.AI
    old_ophi, old_ob = S.OPHI0, S.OB0
    try:
        S.OPHI0 = 1.0 - om - S.OR0
        S.OB0 = ombh2 / h**2
        r = S.node(m_bg, dc, branch, ai=ai)
    finally:
        S.OPHI0, S.OB0 = old_ophi, old_ob
    sol = r["_sol"]

    # ---- eps и omega_c(rec) до CAMB: рекомбинация идёт при omega_c(rec)
    Ob = ombh2 / h**2
    u_0, x_0, ls_0 = sol.sol(0.0)
    rc_0 = math.exp(ls_0)
    E2_0 = ((S.OR0 + Ob + rc_0 + m_bg*m_bg*u_0*u_0/6.0)
            / (1.0 - x_0*x_0))
    Oc = rc_0 / E2_0
    u_r = float(sol.sol(math.log(1.0 / 1100.0))[0])
    eps = math.exp(dc * (u_r - u_0)) - 1.0
    omch2_rec = Oc * h * h * (1.0 + eps)
    if omch2 is None:
        omch2 = omch2_rec

    z1 = np.geomspace(1e-3, 1e6, 3000)
    z2 = np.linspace(500.0, 1600.0, 3000)
    z = np.unique(np.concatenate([z1, z2, [0.0]]))
    a = 1.0 / (1.0 + z)
    order = np.argsort(a)
    z, a = z[order], a[order]

    if early:
        a = np.r_[np.geomspace(5e-8, a[0], 513)[:-1], a]
        z = np.r_[1.0 / a[:512] - 1.0, z]

    # ---- состояние солвера; ниже AI — радиационная экстраполяция
    AI = ai
    u = np.empty_like(a); x = np.empty_like(a); rc = np.empty_like(a)
    msk = a >= AI
    st = sol.sol(np.log(a[msk]))
    u[msk], x[msk] = st[0], st[1]
    rc[msk] = np.exp(st[2])
    u[~msk] = st[0][0]; x[~msk] = st[1][0]
    rc[~msk] = rc[msk][0] * (a[~msk] / AI) ** -3.0
    E2 = ((S.OR0 * a**-4 + Ob * a**-3 + rc + m_bg*m_bg*u*u/6.0)
          / (1.0 - x*x))
    E = np.sqrt(E2)
    Hc = a * E
    Hp = E

    Og = 2.4729e-5 / h**2
    Onu = S.OR0 - Og                 # точное замыкание с OR0 солвера
    neff_eff = Onu / (0.2271 * Og)
    Om = float(rc[-1] / E2[-1] + Ob)
    Oc = float(rc[-1] / E2[-1])
    rho_c = 3.0 * rc
    rho_b = 3.0 * Ob * a**-3
    rho_g = 3.0 * Og * a**-4
    rho_nu = 3.0 * Onu * a**-4
    V = 0.5 * m_bg * m_bg * u * u
    dV = m_bg * m_bg * u

    # ---- рекомбинация из CAMB (одна на контроль и семью)
    p = camb.CAMBparams()
    p.set_cosmology(H0=100.0*h, ombh2=ombh2, omch2=omch2, tau=tau,
                    mnu=0.0, num_massive_neutrinos=0, nnu=neff)
    p.set_for_lmax(2500, lens_potential_accuracy=1)
    res = camb.get_results(p)
    bg = res.get_background_redshift_evolution(
        z, vars=["x_e", "opacity", "visibility", "cs2b", "T_b"])
    H0_MPC = 100.0 * h / C_KMS
    opacity = bg["opacity"] / H0_MPC
    x_e = bg["x_e"]; T_b = bg["T_b"]; cs2b = bg["cs2b"]

    # tau(a) на семейном H; g = opacity*exp(-tau)
    integ = opacity / (a * a * E)
    tau_arr = np.zeros_like(a)
    for i in range(len(a) - 2, -1, -1):
        tau_arr[i] = tau_arr[i+1] + 0.5*(integ[i] + integ[i+1])*(a[i+1] - a[i])
    g = opacity * np.exp(-tau_arr)

    # eta(a) = int_0^a da/(a^2 E); недостающий кусок 0..a_min — в радиации
    inv = 1.0 / (a * a * E)
    eta = np.zeros_like(a)
    for i in range(1, len(a)):
        eta[i] = eta[i-1] + 0.5*(inv[i] + inv[i-1])*(a[i] - a[i-1])
    eta += a[0] / np.sqrt(S.OR0)
    eta0 = float(eta[-1])

    ig = np.argmin(np.abs(a - 1.0/1100.0))
    dp = res.get_derived_params()
    dlnE = np.gradient(np.log(E), np.log(a))
    out = dict(z=z, a=a, H_conf=Hc, H_phys=Hp, eta=eta, tau=tau_arr, g=g,
               opacity=opacity, rho_c=rho_c, rho_b=rho_b, rho_g=rho_g,
               rho_nu=rho_nu, x_e=x_e, T_b=T_b, cs2b=cs2b,
               Om=Om, Ob=Ob, Og=Og, Onu=Onu, Oc=Oc,
               zstar=dp.get("zstar", np.nan), rstar=dp.get("rstar", np.nan),
               rdrag=dp.get("rdrag", np.nan), tau_reio=tau,
               h=h, neff=neff, neff_eff=neff_eff, dc=dc,
               m_bg=m_bg, m_pert=m_pert, family=1,
               u=u, x=x, V=V, dV=dV, dlnE=dlnE, eps=eps)
    os.makedirs(RUN, exist_ok=True)
    fn = os.path.join(RUN, f"cmb_bg_{tag}.npz")
    if early:
        with open(fn + ".partial", "xb") as stream:
            np.savez(stream, **out)
            stream.flush()
            os.fsync(stream.fileno())
        os.rename(fn + ".partial", fn)
    else:
        np.savez(fn, **out)
    print("записано:", fn)
    print(f"  Omega_m = {Om:.6f}  Omega_c = {Oc:.6f}  Omega_b = {Ob:.6f}")
    print(f"  omega_c(0) = {Oc*h*h:.5f}  omega_c(rec) = {Oc*h*h*(1+eps):.5f}  "
          f"eps = {100*eps:+.4f}%")
    print(f"  E0 = {E[-1]:.9f}  R0 = {r['R0']:.6f}  drift = {r['closure_drift']:.2e}")
    print(f"  eta0 = {eta0:.5f} H0^-1  chi* = {(eta0 - eta[ig])/H0_MPC:.1f} Mpc")
    gd = g / (a * a * E)
    print(f"  int g dtau = {np.trapezoid(gd, a):.6f} (должно быть 1)")
    print(f"  z* = {out['zstar']:.2f}  r* = {out['rstar']:.3f}  "
          f"rdrag = {out['rdrag']:.3f}")
    return fn


def build(tag="stage1_planck", h=0.6890, ombh2=0.02237, omch2=0.1200,
          tau=0.054, mnu=0.0, nmass=0, neff=3.044):
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=100*h, ombh2=ombh2, omch2=omch2, tau=tau,
                    mnu=mnu, num_massive_neutrinos=nmass,
                    nnu=neff)
    p.set_for_lmax(2500, lens_potential_accuracy=1)
    r = camb.get_results(p)

    # сетка: лог + плотная около рекомбинации
    z1 = np.geomspace(1e-3, 1e6, 3000)
    z2 = np.linspace(500.0, 1600.0, 3000)
    z = np.unique(np.concatenate([z1, z2]))
    z = z[(z >= 0) & (z <= 1e6)]
    a = 1.0 / (1.0 + z)
    order = np.argsort(a)
    z, a = z[order], a[order]

    bg = r.get_background_redshift_evolution(
        z, vars=["x_e", "opacity", "visibility", "cs2b", "T_b"])
    # H_conf в H0=1: a*H(z), H(z) в Mpc^-1 / H0_MPC
    H = np.array([r.h_of_z(float(zz)) for zz in z])  # Mpc^-1
    H0 = 100.0 * h / 299792.458
    Hphys = H / H0          # физический H в единицах H0
    Hc = a * Hphys          # конформный H = aH в единицах H0
    # dtau = da/(a^2 Hphys) в H0^-1; g и opacity — в H0
    opacity = bg["opacity"] / H0
    g = bg["visibility"] / H0
    integrand = opacity / (a*a*Hphys)
    # tau(a) = int_a^1 opacity da'/(a'^2 Hphys); a возрастает
    tau_cum = np.zeros_like(a)
    for i in range(len(a)-2, -1, -1):
        tau_cum[i] = tau_cum[i+1] + 0.5*(integrand[i]+integrand[i+1])*(a[i+1]-a[i])
    tau_arr = tau_cum

    Om = (ombh2 + omch2) / h**2
    Ob = ombh2 / h**2
    Og = 2.4729e-5 / h**2 * (2.7255/2.7255)**4
    Onu = 0.2271 * 3.046 * Og
    Oc = Om - Ob
    rho_c = 3*Oc*a**-3
    rho_b = 3*Ob*a**-3
    rho_g = 3*Og*a**-4
    rho_nu = 3*Onu*a**-4

    eta = r.conformal_time(z) * (100.0*h/299792.458)   # конформный возраст в H0^-1
    dp = r.get_derived_params()
    out = dict(z=z, a=a, H_conf=Hc, H_phys=Hphys, eta=eta, tau=tau_arr, g=g, opacity=opacity,
               rho_c=rho_c, rho_b=rho_b, rho_g=rho_g, rho_nu=rho_nu,
               x_e=bg["x_e"], T_b=bg["T_b"], cs2b=bg["cs2b"],
               Om=Om, Ob=Ob, Og=Og, Onu=Onu, Oc=Oc,
               zstar=dp.get("zstar", np.nan), rstar=dp.get("rstar", np.nan),
               rdrag=dp.get("rdrag", np.nan), tau_reio=tau)
    os.makedirs(RUN, exist_ok=True)
    fn = os.path.join(RUN, f"cmb_bg_{tag}.npz")
    np.savez(fn, **out)
    print("записано:", fn)
    print(f"  z* = {out['zstar']:.2f}  r* = {out['rstar']:.3f}  "
          f"rdrag = {out['rdrag']:.3f}  tau_reio = {out['tau_reio']:.4f}")
    print(f"  Omega_m = {Om:.5f}  Omega_b = {Ob:.5f}  Omega_g = {Og:.6e}  "
          f"Omega_nu = {Onu:.6e}")
    # контроль: интеграл g dtau = 1
    gd = g/(a*a*Hphys)
    I = np.trapezoid(gd, a)
    print(f"  int g dtau = {I:.6f} (должно быть 1)")
    return fn


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="stage1_planck")
    ap.add_argument("--h", type=float, default=0.6890)
    ap.add_argument("--ombh2", type=float, default=0.02237)
    ap.add_argument("--omch2", type=float, default=0.12)
    ap.add_argument("--tau", type=float, default=0.054)
    a = ap.parse_args()
    build(a.tag, a.h, a.ombh2, a.omch2, a.tau)
