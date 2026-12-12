"""Nature of the pole: is D = k^2 - 3 H_conf^2 x^2 a removable 0/0?

For a row of the family: solve the free-Phi trajectory (DOP853+Radau,
same tolerances as the freeze), then along it evaluate

    D(N) = 2 (k^2 - 3 a^2 E^2 x^2)
    A(N) = delta_f + drho0 + 3 Hc (q_f + q_phi)/k + 6 E^2 x^2 a^2 Pi/k^2
    C(N) = 2 D Phi + a^2 A          (Poisson constraint residual)

The algebraic form is Phi_alg = -a^2 A / (2D).  If the constraint is
preserved, C ~ 0, hence at D = 0 also A = 0 and Phi_alg has a finite
limit equal to the free Phi: the pole is removable, not physical.
"""
import importlib.util
import json
import os
import sys
import time
import numpy as np

sys.path.insert(0, "/tmp/opencode")
from beta_quad_idx0_20261212 import M, phi_alg_tc

BASE = "/root/Field-Exhale/Linux/Данные-КМВ/"
BGFILE = BASE + "cmb_bg_family_m09_dc006_ai1e8.npz"
REF = BASE + "cmb11b_checkpoint_recover_k03_20261211.npz"
SQ6 = np.sqrt(6.0)


def diag_row(idx, a_start=1e-6):
    ks = np.load(REF)["ks"]
    k_mpc = float(ks[idx])
    b = M.Bg(BGFILE)
    M.H0_MPC = 100.0 * float(b.d["h"]) / 299792.458
    M.A_START = a_start
    M.A_TC = 1.0 / 20001.0
    k = k_mpc / M.H0_MPC
    N = M.make_grid()
    N0 = N[0]
    orig_init = M.initial_tc_fam

    def proj_init(kk, bb):
        y = orig_init(kk, bb)
        y[-1] = phi_alg_tc(y, kk, bb, N0)
        return y

    M.initial_tc_fam = proj_init
    t0 = time.time()
    try:
        Y = M.solve_k(k, b, N)
    finally:
        M.initial_tc_fam = orig_init
    ts = time.time() - t0

    m = len(N)
    D = np.empty(m)
    A = np.empty(m)
    C = np.empty(m)
    Phi = np.empty(m)
    aHx = np.empty(m)
    for i in range(m):
        a = np.exp(N[i])
        Hc = float(b.Hc(N[i]))
        E = Hc / a
        rc = float(b.rc(N[i]))
        rb = 3.0 * b.Ob * a ** -3
        rg = 3.0 * b.Og * a ** -4
        rn = 3.0 * b.Onu * a ** -4
        u = float(b.u(N[i]))
        x = float(b.x(N[i]))
        (Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr,
         G, Efromstate, chi, chip, Phi_i) = M.unpack_full_fam(Y[:, i], k)
        delta_f = rg * Dg + rn * Dr + rb * Db + rc * Dc
        q_f = rg * qg + rn * qr + rb * vb + rc * vc
        Pi = rg * Pg + rn * Pr
        drho0 = SQ6 * E * E * x * chip + b.m_bg * b.m_bg * u * chi
        q_phi = k * E * SQ6 * x * chi / a
        D[i] = 2.0 * (k * k - 3.0 * a * a * E * E * x * x)
        A[i] = (delta_f + drho0 + 3.0 * Hc * (q_f + q_phi) / k
                + 6.0 * E * E * x * x * a * a * Pi / (k * k))
        Phi[i] = float(Phi_i)
        C[i] = D[i] * Phi[i] + a * a * A[i]
        aHx[i] = a * Hc * abs(x)

    # constraint residual, relative to the two terms that cancel
    scale = np.abs(D * Phi) + np.abs(a * a * A)
    relC = np.abs(C) / np.maximum(scale, 1e-300)

    Dmax = np.max(np.abs(D))
    # sign changes of D -> pole crossings inside the solved range
    s = np.sign(D)
    cross = np.where(s[:-1] * s[1:] < 0)[0]
    roots = []
    for j in cross:
        d0, d1 = D[j], D[j + 1]
        w = d0 / (d0 - d1)
        Nr = N[j] + w * (N[j + 1] - N[j])
        slope = (d1 - d0) / (N[j + 1] - N[j])
        A_r = A[j] + w * (A[j + 1] - A[j])
        C_r = C[j] + w * (C[j + 1] - C[j])
        Phi_r = Phi[j] + w * (Phi[j + 1] - Phi[j])
        a_r = np.exp(Nr)
        roots.append(dict(
            N=float(Nr), a=float(a_r), D_slope=float(slope),
            A_at_root=float(A_r), C_at_root=float(C_r),
            Phi_at_root=float(Phi_r),
            A_over_Dslope=float(abs(A_r) / abs(slope)),
            step_dN=float(N[j + 1] - N[j]),
        ))

    # conditioning of the algebraic form away from the root:
    # |Phi_alg - Phi| should scale as 1/|D|
    mask = (np.abs(D) > 1e-4 * Dmax) & (np.abs(D) < 1e-1 * Dmax)
    Phi_alg = np.where(np.abs(D) > 0, -np.exp(2 * N) * A / (2 * D), np.nan)
    err = np.abs(Phi_alg - Phi)
    fit = None
    if np.count_nonzero(mask) > 10:
        xf = 1.0 / np.abs(D[mask])
        yf = err[mask]
        # err = s / |D|  ->  s = median(err * |D|)
        fit = dict(s=float(np.median(yf * np.abs(D[mask]))),
                   n=int(np.count_nonzero(mask)),
                   max_err=float(np.max(yf)),
                   min_D_frac=float(np.min(np.abs(D[mask]) / Dmax)))

    i_min = int(np.argmin(np.abs(D)))
    out = dict(
        idx=idx, k_mpc=k_mpc, k_over_H0=float(k * M.H0_MPC),
        solve_s=round(ts, 2), n_steps=m,
        D_max=float(Dmax), D_min_abs=float(np.abs(D[i_min])),
        N_at_min=float(N[i_min]), relC_max=float(np.max(relC)),
        relC_median=float(np.median(relC)),
        Phi_at_min=float(Phi[i_min]),
        roots=roots, cond_fit=fit,
    )
    tag = f"idx{idx:03d}"
    np.savez(f"/tmp/opencode/pole_{tag}.npz",
             N=N, D=D, A=A, C=C, Phi=Phi, aHx=aHx, relC=relC,
             k=k, idx=idx)
    print(json.dumps(out, ensure_ascii=False), flush=True)
    return out


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        diag_row(int(arg))
