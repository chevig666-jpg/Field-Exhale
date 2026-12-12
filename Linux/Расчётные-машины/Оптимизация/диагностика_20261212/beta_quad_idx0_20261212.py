"""beta(a) quadrature for the free-Phi constraint residual at one k.

Run with the patched module /tmp/opencode/cmb11b_free.py.
The free-Phi trajectory is projected at a_start so that C(N0)=0.
"""
import importlib.util
import sys
import time
import numpy as np

spec = importlib.util.spec_from_file_location("cmb11b_free", "/tmp/opencode/cmb11b_free.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def phi_alg_tc(y, k, b, N):
    a = np.exp(N)
    Hc = float(b.Hc(N))
    E = Hc / a
    rc = float(b.rc(N)); rb = 3.0 * b.Ob * a**-3
    rg = 3.0 * b.Og * a**-4; rn = 3.0 * b.Onu * a**-4
    u = float(b.u(N)); x = float(b.x(N))
    Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G, chi, chip, Phi = M.unpack_tc_fam(y, k, b)
    Pg = 0.0
    Pa, Psia, Phi_pa, deltaa, qa, Pia = M.metric_fam(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
        rc, rb, rg, rn, chi, chip, u, x, E, b.m_bg, b.dc, Phi=None)
    return float(Pa)


def phi_alg_full(y, k, b, N, bg):
    a = np.exp(N)
    Hc = bg["Hc"]; E = bg["E"]
    rc = bg["rc"]; rb = bg["rb"]; rg = bg["rg"]; rn = bg["rn"]
    u = bg["u"]; x = bg["x"]
    (Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr, G, Ep,
     chi, chip, Phi) = M.unpack_full_fam(y, k)
    Pa, Psia, Phi_pa, deltaa, qa, Pia = M.metric_fam(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
        rc, rb, rg, rn, chi, chip, u, x, E, b.m_bg, b.dc, Phi=None)
    return float(Pa)


def run(bgfile, k_mpc, tag):
    b = M.Bg(bgfile)
    M.H0_MPC = 100.0 * float(b.d["h"]) / 299792.458
    M.A_START = 1e-6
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
    dt = time.time() - t0
    print(f"{tag}: solve {dt:.2f} s, state {Y.shape}", flush=True)

    a = np.exp(N)
    Hc = np.asarray(b.Hc(N), dtype=float)
    E = Hc / a
    rc = np.asarray(b.rc(N), dtype=float)
    rb = 3.0 * b.Ob * a**-3
    rg = 3.0 * b.Og * a**-4
    rn = 3.0 * b.Onu * a**-4
    u = np.asarray(b.u(N), dtype=float)
    x = np.asarray(b.x(N), dtype=float)
    bg = dict(Hc=Hc, E=E, rc=rc, rb=rb, rg=rg, rn=rn, u=u, x=x)

    n = Y.shape[1]
    C = np.empty(n); phi = np.empty(n); phia = np.empty(n)
    dphi = np.empty(n); dphia = np.empty(n); beta = np.empty(n)
    alpha = np.empty(n)
    for i in range(n):
        y = Y[:, i]
        pa = phi_alg_full(y, k, b, N[i], {key: val[i] for key, val in bg.items()})
        f = M.rhs_full_fam(N[i], y, k, b)
        phia[i] = pa
        phi[i] = y[-1]
        C[i] = y[-1] - pa
        dphi[i] = f[-1]
        # directional derivative of Phi_alg along the free flow
        scale = max(1.0, np.max(np.abs(y)))
        h = 1e-6 * scale / max(1.0, np.max(np.abs(f)))
        yp = y + h * f
        ym = y - h * f
        pap = phi_alg_full(yp, k, b, N[i], {key: val[i] for key, val in bg.items()})
        pam = phi_alg_full(ym, k, b, N[i], {key: val[i] for key, val in bg.items()})
        dphia[i] = (pap - pam) / (2.0 * h)
        beta[i] = dphi[i] - dphia[i]
        # alpha = d(dPhi/dN)/dPhi at fixed state
        delta = 1e-3 * max(1.0, abs(y[-1]))
        ypp = y.copy(); ypp[-1] += delta
        ymm = y.copy(); ymm[-1] -= delta
        fp = M.rhs_full_fam(N[i], ypp, k, b)[-1]
        fm = M.rhs_full_fam(N[i], ymm, k, b)[-1]
        alpha[i] = (fp - fm) / (2.0 * delta)

    A = np.zeros(n)
    A[1:] = np.cumsum(0.5 * (alpha[:-1] + alpha[1:]) * np.diff(N))
    g = np.exp(-A) * beta
    J = np.zeros(n)
    J[1:] = np.cumsum(0.5 * (g[:-1] + g[1:]) * np.diff(N))
    Cpred = np.exp(A) * J

    imax = int(np.argmax(np.abs(C)))
    bmax = int(np.argmax(np.abs(beta)))
    print(f"  max|C| {np.max(np.abs(C)):.6e} at a {a[imax]:.6e}", flush=True)
    print(f"  max|beta| {np.max(np.abs(beta)):.6e} at a {a[bmax]:.6e}", flush=True)
    print(f"  alpha range [{np.min(alpha):.6e}, {np.max(alpha):.6e}]", flush=True)
    mask = np.abs(C) > 1e-8 * np.max(np.abs(C))
    rel = np.abs(Cpred[mask] - C[mask]) / np.abs(C[mask])
    print(f"  quadrature max rel err {np.max(rel):.3e} on {mask.sum()} pts", flush=True)

    anchors = [1e-6, 1.0164952297389982e-5, 1e-4, 1e-3, 1e-2, 0.1, 0.5, 1.0]
    for a0 in anchors:
        i = int(np.argmin(np.abs(a - a0)))
        print(f"  a {a[i]:.6e} C {C[i]:+.6e} Cpred {Cpred[i]:+.6e} "
              f"beta {beta[i]:+.6e} alpha {alpha[i]:+.6e}", flush=True)

    np.savez(f"/tmp/opencode/beta_quad_{tag}.npz",
             N=N, a=a, C=C, phi=phi, phia=phia, dphi=dphi,
             dphia=dphia, beta=beta, alpha=alpha, Cpred=Cpred, k=k,
             k_mpc=k_mpc, bgfile=bgfile)
    return dict(tag=tag, C=C, beta=beta, alpha=alpha, Cpred=Cpred,
                a=a, N=N, phi=phi, phia=phia)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    base = "/root/Field-Exhale/Linux/Данные-КМВ/"
    jobs = []
    if which in ("both", "family"):
        jobs.append((base + "cmb_bg_family_m09_dc006_ai1e8.npz", 1e-5, "family_idx0"))
    if which in ("both", "r2"):
        jobs.append((base + "cmb_bg_family_m09_dc000.npz", 1e-5, "r2_idx0"))
    for bgfile, k_mpc, tag in jobs:
        run(bgfile, k_mpc, tag)
