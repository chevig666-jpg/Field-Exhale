"""Фон и видимость для 11b: таблица из CAMB (запускать venv-питоном).

    /tmp/opencode/venv/bin/python cmb11b_bg.py --tag lcdm

Пишет /tmp/opencode/run/cmb_bg_<tag>.npz:
    z, a, H_conf [H0], tau [H0^-1], g [H0], opacity [H0],
    rho_c, rho_b, rho_g, rho_nu [3*Omega, H0=1],
    tau_reio, zstar, rstar, rdrag
"""
from __future__ import annotations
import argparse, json, os, sys
import numpy as np

RUN = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..",
                                   "Данные-КМВ"))
H0_MPC = 100.0 / 299792.458  # H0 в Mpc^-1 при h=1


def build(tag="stage1_planck", h=0.6890, ombh2=0.02237, omch2=0.1200,
          tau=0.054, mnu=0.0, nmass=0):
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=100*h, ombh2=ombh2, omch2=omch2, tau=tau,
                    mnu=mnu, num_massive_neutrinos=nmass)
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
