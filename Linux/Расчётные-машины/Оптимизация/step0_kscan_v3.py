"""Step 0 closure, v3: k-scan with the full hierarchy from z = 5000.

Self-contained: paths are taken from this file, not from /tmp.  Run with the
system python (numpy, scipy, camb are installed):

    python step0_kscan_v3.py

Writes kscan_v3_<k>.npz and step0_kscan_v3.json into step0_out/ next to this
file.  The validation result is quoted in
Отчёты-расчётов/report_step0_kscan_20261205.md.
"""
import json
import os
import sys
import time

import numpy as np
import camb
from scipy.interpolate import CubicSpline
from scipy.special import spherical_jn

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cmb11b as M
from diag_total import bf_bg

OUT = os.path.join(HERE, "step0_out")
KS = [0.005, 0.0075, 0.01, 0.015, 0.02, 0.03, 0.05, 0.08]
Z_TC = 5000.0
BOOST = {0.08: 10}
LMAX = 120
LMAX_CAMB = 850
N_UNIFORM = 20000


def camb_data(boost):
    p = camb.CAMBparams()
    p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200, tau=0.054,
                    mnu=0.0, num_massive_neutrinos=0)
    p.set_for_lmax(LMAX_CAMB, lens_potential_accuracy=1)
    p.Accuracy.BessIntBoost = boost
    from camb.initialpower import InitialPowerLaw
    p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    r = camb.get_results(p)
    d = r.get_cmb_transfer_data("scalar")
    return np.asarray(d.L, dtype=int), np.asarray(d.q), d.delta_p_l_k[0]


def fit(th, dl):
    c = np.dot(th, dl) / np.dot(dl, dl)
    res = th - c * dl
    rms = np.sqrt(np.mean(res ** 2)) / np.sqrt(np.mean(th ** 2))
    return float(c), float(100 * rms)


def bands(th, dl, Ls):
    out = {}
    for lo, hi in [(2, 3), (4, 10), (10, 30), (30, 100),
                   (100, 200), (200, 300)]:
        m = (Ls >= lo) & (Ls <= hi)
        if not np.any(m):
            out[f"{lo}-{hi}"] = [None, None]
            continue
        c = np.dot(th[m], dl[m]) / np.dot(dl[m], dl[m])
        rr = th[m] - c * dl[m]
        out[f"{lo}-{hi}"] = [float(c),
                             float(100 * np.sqrt(np.mean(rr ** 2))
                                   / np.sqrt(np.mean(th[m] ** 2)))]
    return out


def project(s, q, Ls):
    chi = s["eta0"] - s["eta"]
    order = np.argsort(chi)
    chi = chi[order]
    S = s["S"][order]
    cu = np.linspace(chi[0], chi[-1], N_UNIFORM)
    Su = CubicSpline(chi, S)(cu)
    w = np.zeros_like(cu)
    w[1:-1] = 0.5 * (cu[2:] - cu[:-2])
    w[0] = 0.5 * (cu[1] - cu[0])
    w[-1] = 0.5 * (cu[-1] - cu[-2])
    J = spherical_jn(Ls[:, None].astype(float),
                     (q / M.H0_MPC) * cu[None, :])
    return J @ (Su * w)


def main():
    os.makedirs(OUT, exist_ok=True)
    M.A_TC = 1.0 / Z_TC
    M.LMAX = LMAX
    b = bf_bg()
    N = M.make_grid()
    rows = []
    for k_mpc in KS:
        t0 = time.time()
        boost = BOOST.get(k_mpc, 5)
        Ls_all, q_all, dl_all = camb_data(boost)
        k = k_mpc / M.H0_MPC
        Y = M.solve_k(k, b, N)
        s = M.source_grid(k, Y, b, N)
        iq = int(np.argmin(np.abs(q_all - k_mpc)))
        q = float(q_all[iq])
        dl = dl_all[:, iq]
        sel = (Ls_all >= 2) & (Ls_all <= LMAX)
        Ls = Ls_all[sel]
        dl = dl[sel]
        th = project(s, q, Ls)
        c_new, rms_new = fit(th, dl)
        sel4 = Ls >= 4
        c_4, rms_4 = fit(th[sel4], dl[sel4])
        th_old = M.theta_l(s, LMAX, k)[Ls - 2]
        c_old, rms_old = fit(th_old, dl)
        row = dict(k_mpc=k_mpc, q=q, boost=boost,
                   c_new=c_new, rms_new=rms_new,
                   c_4=c_4, rms_4=rms_4,
                   c_old=c_old, rms_old=rms_old,
                   bands_new=bands(th, dl, Ls),
                   seconds=round(time.time() - t0, 1))
        rows.append(row)
        print(f"k={k_mpc:.5f} q={q:.8f} boost={boost}  uniform: "
              f"c={c_new: .5f} rms={rms_new:5.2f}%  "
              f"l>=4: c={c_4: .5f} rms={rms_4:5.2f}%  "
              f"ODE-grid: c={c_old: .5f} rms={rms_old:5.2f}%  "
              f"({row['seconds']} s)", flush=True)
        for name, (cc, rr) in row["bands_new"].items():
            if cc is None:
                print(f"    {name:>7s}: —", flush=True)
            else:
                print(f"    {name:>7s}: c={cc: .5f} rms={rr:5.2f}%",
                      flush=True)
        np.savez(os.path.join(OUT, f"kscan_v3_{k_mpc:.5f}.npz"),
                 Ls=Ls, dl=dl, th_new=th, th_old=th_old, q=q,
                 eta=s["eta"], eta0=s["eta0"], S=s["S"])
    with open(os.path.join(OUT, "step0_kscan_v3.json"), "w") as f:
        json.dump(rows, f, indent=2)
    print("saved step0_kscan_v3.json")


if __name__ == "__main__":
    main()
