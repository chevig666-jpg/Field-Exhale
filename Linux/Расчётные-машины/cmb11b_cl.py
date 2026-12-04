"""Модуль 11b, этап 1: TT-спектр из собственной иерархии.

    /tmp/opencode/venv/bin/python cmb11b_cl.py [--nk 200] [--lmax 1500] [--tag lcdm]

Считает Theta_l(k) для сетки k, интегрирует
    C_l = (16*pi/9) A_s * int dlnk (k/k0)^(ns-1) |Theta_l|^2
(k в Mpc^-1) и сравнивает с CAMB (без линзирования).
"""
from __future__ import annotations
import argparse, json, os, time
import numpy as np
from multiprocessing import Pool

import cmb11b as M

A_S = 2.1e-9
NS = 0.965
K0 = 0.05


def worker(args):
    k_mpc, lmax, tag = args
    b = M.Bg(os.path.join(M.RUN, f"cmb_bg_{tag}.npz"))
    k = k_mpc / M.H0_MPC
    s1, s2 = M.solve_k(k, b)
    N = M.make_grid()
    s = M.source_grid(k, s1, s2, b, N)
    th = M.theta_l(s, lmax, k)
    return k_mpc, th


def cl_from_transfers(ks, TH):
    dlnk = np.gradient(np.log(ks))
    w = (16*np.pi/9)*A_S*(ks/K0)**(NS-1)*dlnk
    return np.sum(TH**2*w[:, None], axis=0), w


def camb_cl(lmax, tag="lcdm"):
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=70, ombh2=0.02237, omch2=0.12, tau=0.054,
                    mnu=0.06, num_massive_neutrinos=1)
    p.set_for_lmax(lmax, lens_potential_accuracy=0)
    p.DoLensing = False
    p.set_accuracy(AccuracyBoost=2.0)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit="muK")["unlensed_scalar"][:, 0]
    return cl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nk", type=int, default=200)
    ap.add_argument("--lmax", type=int, default=1500)
    ap.add_argument("--tag", default="lcdm")
    ap.add_argument("--procs", type=int, default=7)
    a = ap.parse_args()

    ks = np.geomspace(1e-5, 0.3, a.nk)
    t0 = time.time()
    with Pool(a.procs) as pool:
        res = pool.map(worker, [(float(k), a.lmax, a.tag) for k in ks],
                       chunksize=1)
    ks = np.array([r[0] for r in res])
    TH = np.array([r[1] for r in res])
    print(f"решено {len(ks)} k за {time.time()-t0:.0f} c")
    Cl, w = cl_from_transfers(ks, TH)
    ls = np.arange(2, a.lmax+1)
    Clc = camb_cl(a.lmax)[2:a.lmax+1]
    print("\n l      C_l наш [мкК2]   C_l CAMB      отн.")
    for l in [2, 5, 10, 20, 30, 50, 80, 100, 150, 200, 250, 300, 400,
              500, 600, 700, 800, 900, 1000, 1200, 1500]:
        if l > a.lmax:
            continue
        i = l-2
        print(f"{l:5d} {Cl[i]:14.4e} {Clc[i]:14.4e} {Cl[i]/Clc[i]:9.4f}")
    np.savez(os.path.join(M.RUN, f"cmb11b_cl_{a.tag}.npz"),
             ks=ks, TH=TH, Cl=Cl, Cl_camb=Clc, ls=ls)
    print("сохранено:", os.path.join(M.RUN, f"cmb11b_cl_{a.tag}.npz"))


if __name__ == "__main__":
    main()
