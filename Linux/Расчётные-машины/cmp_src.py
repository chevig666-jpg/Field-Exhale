"""Сравнение компонент источника 11b с CAMB (k=0.02)."""
import os
import numpy as np
import cmb11b as M


def main(k_mpc=0.02):
    b = M.Bg(os.path.join(M.RUN, "cmb_bg_lcdm.npz"))
    k = k_mpc / M.H0_MPC
    s1, s2 = M.solve_k(k, b, verbose=True)
    N = M.make_grid()
    s = M.source_grid(k, s1, s2, b, N)
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=70, ombh2=0.02237, omch2=0.12, tau=0.054,
                    mnu=0.06, num_massive_neutrinos=1)
    p.set_for_lmax(2500, lens_potential_accuracy=1)
    r = camb.get_results(p)
    eta = s["eta"] / M.H0_MPC
    vars = ["a", "H", "delta_photon", "v_newtonian_baryon", "Weyl",
            "etak", "T_source"]
    out = r.get_time_evolution(np.array([k_mpc]), eta, vars=vars)[0]
    dg = out[:, 2]; vb = out[:, 3]; wy = out[:, 4]; etak = out[:, 5]
    ts = out[:, 6]
    g, g1, g2 = np.array([b.vis(t) for t in s["tau"]]).T
    mono = g*(dg/4.0 + wy - etak/k)
    isw = (np.gradient(wy, s["eta"]))*np.exp(-s["tau"])
    dop = np.gradient(g*vb, s["eta"])/k
    quad = ts - mono - isw - dop
    print("  z      mono_наш   mono_CAMB   dop_наш   dop_CAMB   "
          "isw_наш   isw_CAMB   quad_наш  quad_CAMB")
    z = 1.0/np.exp(s["N"]) - 1.0
    idx = np.where((z < 1600) & (z > 500))[0]
    for i in idx[::max(1, len(idx)//16)]:
        print(f"{z[i]:7.1f} {s['mono'][i]:10.4e} {mono[i]:10.4e} "
              f"{s['dop'][i]:9.3e} {dop[i]:9.3e} "
              f"{s['isw'][i]:9.3e} {isw[i]:9.3e} "
              f"{s['quad'][i]:9.3e} {quad[i]:9.3e}")


if __name__ == "__main__":
    main()
