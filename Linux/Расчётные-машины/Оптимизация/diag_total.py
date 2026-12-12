"""Diagnostics for step 0 of 11b: total and component Theta_l / Delta_l.

Self-contained: paths are taken from this file, not from the current
directory.  Run with the system python (numpy, scipy, camb are installed):

    python diag_total.py [--bf]

Writes theta_bf.npz / theta_npz.npz into step0_out/ next to this file.
"""
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cmb11b as M

BG = os.path.normpath(os.path.join(HERE, "..", "..", "Данные-КМВ",
                                   "cmb_bg_stage1_planck.npz"))
OUT = os.path.join(HERE, "step0_out")
K_MPC = 0.02


def bf_bg(bg_path=None):
    """Background with Hc replaced by sqrt(a^2 (rho + 3 Omega_Lambda)/3)."""
    b = M.Bg(bg_path or BG)
    d = b.d
    a = d["a"]
    rho = d["rho_c"] + d["rho_b"] + d["rho_g"] + d["rho_nu"]
    OL = 1.0 - float(d["Om"]) - float(d["Og"]) - float(d["Onu"])
    Hbf = np.sqrt(a * a * (rho + 3.0 * OL) / 3.0)
    b.Hc = CubicSpline(b.N, Hbf)
    b.Hbf = Hbf
    return b


def camb_delta(k_mpc=K_MPC, lmax=300):
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200, tau=0.054,
                    mnu=0.0, num_massive_neutrinos=0)
    p.set_for_lmax(2500, lens_potential_accuracy=1)
    from camb.initialpower import InitialPowerLaw
    p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    r = camb.get_results(p)
    data = r.get_cmb_transfer_data("scalar")
    iq = int(np.argmin(np.abs(data.q - k_mpc)))
    Ls = np.asarray(data.L, dtype=int)
    dl = data.delta_p_l_k[0, :, iq]
    sel = (Ls >= 2) & (Ls <= lmax)
    return Ls[sel], dl[sel], data.q[iq], r


def fit_ratio(th, dl):
    c = np.dot(th, dl) / np.dot(dl, dl)
    res = th - c * dl
    rms = np.sqrt(np.mean(res ** 2)) / np.sqrt(np.mean(th ** 2))
    corr = np.corrcoef(th, dl)[0, 1]
    return c, rms, corr


def bands(th, dl, Ls):
    out = []
    for lo, hi in [(2, 30), (30, 100), (100, 200), (200, 300)]:
        m = (Ls >= lo) & (Ls <= hi)
        out.append((lo, hi, np.median(th[m] / dl[m])))
    return out


def run(bf=False, lmax=300):
    os.makedirs(OUT, exist_ok=True)
    b = bf_bg() if bf else M.Bg(BG)
    M.set_h0(M.bg_h(b))
    k = K_MPC / M.h0()
    N = M.make_grid()
    Y = M.solve_k(k, b, N, verbose=True)
    s = M.source_grid(k, Y, b, N)
    Ls, dl, q, r = camb_delta(lmax=lmax)
    th = M.theta_l(s, lmax, k)[Ls - 2]
    c, rms, corr = fit_ratio(th, dl)
    print(f"\n=== {'BF' if bf else 'NPZ'} background ===")
    print(f"q={q:.8f}  best c={c:.6e}  residual={rms * 100:.2f}%  "
          f"corr={corr:.6f}")
    print("bands:")
    for lo, hi, med in bands(th, dl, Ls):
        print(f"  {lo:3d}-{hi:3d}: {med: .6e}")
    print("component thetas at l=2,200:")
    for name in ["S", "mono", "isw", "dop", "quad"]:
        t = M.theta_l(dict(s, S=s[name]), lmax, k)
        print(f"  {name:5s} l2={t[0]: .4e} l200={t[198]: .4e}")
    tag = "bf" if bf else "npz"
    np.savez(os.path.join(OUT, f"theta_{tag}.npz"),
             Ls=Ls, dl=dl, th=th, q=q,
             th_mono=M.theta_l(dict(s, S=s["mono"]), lmax, k),
             th_isw=M.theta_l(dict(s, S=s["isw"]), lmax, k),
             th_dop=M.theta_l(dict(s, S=s["dop"]), lmax, k),
             th_quad=M.theta_l(dict(s, S=s["quad"]), lmax, k),
             S=s["S"], mono=s["mono"], isw=s["isw"], dop=s["dop"],
             quad=s["quad"], eta=s["eta"], tau=s["tau"], g=s["g"],
             Phi=s["Phi"], Psi=s["Psi"], N=s["N"])
    return b, s, Ls, dl, th


if __name__ == "__main__":
    run(bf="--bf" in sys.argv, lmax=300)
