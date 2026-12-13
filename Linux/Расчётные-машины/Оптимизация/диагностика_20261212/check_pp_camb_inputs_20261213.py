"""Проверка C_L^phiphi на входах CAMB: проекция + pref + k-интеграл.

Берётся Phi_W(k, chi) из transfer-функций CAMB (столбец 'Weyl'), тот же
профиль подаётся в наш проектор `weyl_from_profile`, C_L^phiphi собирается
тем же `pref` и тем же интегралом по ln k, что и в прогоне, и сравнивается
с `get_lens_potential_cls()[:,0]` самого CAMB.

Это изолирует всё новое в линзировании, кроме нашего собственного
Phi_W = (Phi+Psi)/2: если отношение 1, то префактор, ядро, обрыв на chi_rec
и k-интеграл верны, и остаётся только сравнить наши transfer'ы.

Плюс печатает Delta_phi(k=0.02, L) из CAMB-профиля — прямое сравнение с
нашими 2.34e-2 / 2.62e-3 / 5.25e-4 при L = 2 / 10 / 30.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import cmb11b as M  # noqa: E402
import cmb11b_cl as C  # noqa: E402

A_S = 2.1e-9
NS = 0.965
K0 = 0.05
L_SHOW = [2, 3, 5, 10, 20, 30, 50, 100, 200, 300, 500, 800, 1200, 1800, 2500]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bg", default="cmb_bg_stage1_planck.npz")
    ap.add_argument("--lmax", type=int, default=2708)
    ap.add_argument("--n-uniform", type=int, default=4000)
    ap.add_argument("--n-log", type=int, default=300)
    ap.add_argument("--nz", type=int, default=180)
    args = ap.parse_args()

    import camb
    bg = M.Bg(str(Path(M.RUN) / args.bg))
    h = M.bg_h(bg)
    p = C._camb_params(bg, args.lmax, lensing=True)
    res = camb.get_results(p)
    pp = res.get_lens_potential_cls(lmax=args.lmax, raw_cl=True)[:, 0]
    chi0 = float(res.conformal_time(0.0))
    print(f"CAMB: h={h:.5f}, chi(today)={chi0:.1f} Mpc, "
          f"PP(2)={pp[2]:.4e}, PP(50)={pp[50]:.4e}", flush=True)

    zs = np.unique(np.concatenate([
        np.linspace(0.0, 3.0, 12),
        np.geomspace(4.0, 1500.0, args.nz)]))
    zs = zs[zs <= 1500.0]
    chi = np.array([chi0 - float(res.conformal_time(z)) for z in zs])
    print(f"z от {zs[0]:.1f} до {zs[-1]:.0f}, chi от {chi[0]:.2f} до "
          f"{chi[-1]:.1f} Mpc, узлов {len(zs)}", flush=True)

    weyl = None
    kgrid = None
    for j, z in enumerate(zs):
        d = res.get_transfer(z)
        if j == 0:
            keys = [key for key in d if key.lower() in ("weyl", "k/h")]
            print(f"ключи transfer: {sorted(d.keys())[:12]} ...", flush=True)
            kh = np.asarray(d["k/h"], dtype=float)
            kgrid = kh * h
            weyl = np.zeros((len(zs), len(kgrid)))
        weyl[j] = np.asarray(d["Weyl"], dtype=float)

    ks = np.load(str(Path(M.RUN) / "grid_step1_khybrid_lowk_k03_2267.npy"))
    phi1 = np.zeros((len(ks), len(L_SHOW)))
    phi2 = np.zeros_like(phi1)
    for ik, k_mpc in enumerate(ks):
        vals = np.array([np.interp(np.log(k_mpc), np.log(kgrid), weyl[j])
                         for j in range(len(zs))])
        p1 = vals / k_mpc**2
        phi1[ik] = M.weyl_from_profile(chi, p1, L_SHOW, k_mpc,
                                       chi_rec=float(chi[-1]),
                                       n_uniform=args.n_uniform,
                                       n_log=args.n_log)
        phi2[ik] = M.weyl_from_profile(chi, 2.0 * p1, L_SHOW, k_mpc,
                                       chi_rec=float(chi[-1]),
                                       n_uniform=args.n_uniform,
                                       n_log=args.n_log)
        if ik % 400 == 0:
            print(f"  k {ik}/{len(ks)}: k={k_mpc:.2e}", flush=True)

    base = (ks / K0)**(NS - 1.0)
    pref = (16.0 * np.pi / 9.0) * A_S
    for tag, arr in (("Phi=Weyl/k^2", phi1), ("Phi=2Weyl/k^2", phi2)):
        pp_own = pref * np.array([
            np.trapezoid(arr[:, j]**2 * base, x=np.log(ks))
            for j in range(len(L_SHOW))])
        print(f"\n{tag}:", flush=True)
        for j, ell in enumerate(L_SHOW):
            print(f"  L={ell:5d}  ours={pp_own[j]:11.4e}  "
                  f"CAMB={pp[ell]:11.4e}  ratio={pp_own[j]/pp[ell]:8.4f}",
                  flush=True)

    ik = int(np.argmin(np.abs(ks - 0.02)))
    print(f"\nDelta_phi(k={ks[ik]:.5g}) из CAMB-профиля (Phi=2Weyl/k^2):",
          flush=True)
    for j, ell in enumerate(L_SHOW[:6]):
        print(f"  L={ell:4d}  {phi2[ik, j]: .4e}", flush=True)
    print("  наш solve: L=2 2.34e-2, L=10 2.62e-3, L=30 5.25e-4")


if __name__ == "__main__":
    main()
