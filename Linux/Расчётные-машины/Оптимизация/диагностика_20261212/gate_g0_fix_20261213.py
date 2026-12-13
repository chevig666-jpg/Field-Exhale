"""G0 после починки квадратуры: реальные профили k=0.02 и 0.3.

Критерий (prereg v1.3/v1.3a, до прогона):
  |Delta(n) - Delta_ref|/max|Delta_phi| <= 1e-4  при n = 10000 и 15000,
  Delta_ref: n = 200000, n_log = 2000, все l = 2..2708;
  затем G0: max|Delta(10k) - Delta(15k)|/max|Delta_phi| <= 5e-4.
"""
import sys
import time
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M

T0 = time.time()
here = Path(__file__).resolve().parent
d = np.load(here / "weyl_profile_k02_k03_20261213.npz")
LS = np.arange(2, 2709)
# chi в профилях — H0^-1; k в weyl_from_profile тоже H0-единицы.
M.set_h0(M.bg_h(M.Bg(str(Path(M.RUN) / "cmb_bg_stage1_planck.npz"))))


def pulse(msg):
    print(f"[пульс {time.time()-T0:7.1f} с] {msg}", flush=True)


def proj(chi, phiw, k_mpc, chi_rec, n, n_log, chunk):
    return M.weyl_from_profile(chi, phiw, LS, k_mpc/M.h0(), chi_rec,
                               n_uniform=n, n_log=n_log, chunk=chunk)


def old_proj(chi, phiw, k_mpc, chi_rec, n_uniform, n_log):
    """Схема до починки: chi_split=chi_s[2], лог-часть без chi_split."""
    from scipy.special import spherical_jn
    from scipy.interpolate import CubicSpline
    chi_s = np.asarray(chi, float)
    phi_s = np.asarray(phiw, float)
    o = np.argsort(chi_s)
    chi_s, phi_s = chi_s[o], phi_s[o]
    chi_split = float(chi_s[2])
    keep = (chi_s >= chi_split) & (chi_s <= chi_rec)
    sp = CubicSpline(chi_s[keep], phi_s[keep])
    n_hi = n_uniform - n_log
    cu = np.concatenate([np.geomspace(chi_split*1e-3, chi_split, n_log)[:-1],
                         np.linspace(chi_split, chi_rec, n_hi)])
    pw = sp(np.clip(cu, chi_split, chi_rec))
    src = -2.0*(chi_rec - cu)/(chi_rec*cu)*pw
    w = np.zeros_like(cu)
    w[1:-1] = 0.5*(cu[2:] - cu[:-2])
    w[0] = 0.5*(cu[1] - cu[0]); w[-1] = 0.5*(cu[-1] - cu[-2])
    f = src*w
    out = np.empty(len(LS))
    for s in range(0, len(LS), 8):
        p = LS[s:s+8]
        out[s:s+len(p)] = spherical_jn(p[:, None], (k_mpc/M.h0())*cu[None, :]) @ f
    return out


M.set_h0(M.bg_h(M.Bg(str(Path(M.RUN) / "cmb_bg_stage1_planck.npz"))))
ok = True
for k_mpc in (0.02, 0.3):
    chi = d[f"chi_{k_mpc}"]
    phiw = d[f"phiw_{k_mpc}"]
    chi_rec = float(d[f"chirec_{k_mpc}"])
    pulse(f"k={k_mpc}: chi_rec={chi_rec:.4f}, узлов {len(chi)}, "
          f"первый {chi[0]:.3e}")
    ref = proj(chi, phiw, k_mpc, chi_rec, 200000, 2000, 8)
    pulse(f"k={k_mpc}: референс готов, max|Delta_ref|={np.max(np.abs(ref)):.4e}")
    a = proj(chi, phiw, k_mpc, chi_rec, 10000, 400, 8)
    pulse(f"k={k_mpc}: n=10000 готово")
    b = proj(chi, phiw, k_mpc, chi_rec, 15000, 400, 8)
    pulse(f"k={k_mpc}: n=15000 готово")
    m = np.max(np.abs(ref))
    ea = np.abs(a - ref) / m
    eb = np.abs(b - ref) / m
    eab = np.abs(a - b) / m
    ja, jb, jab = np.argmax(ea), np.argmax(eb), np.argmax(eab)
    print(f"k={k_mpc}: max|Delta_ref|={m:.6e}")
    print(f"  n=10k: err={ea[ja]:.3e} при l={LS[ja]}")
    print(f"  n=15k: err={eb[jb]:.3e} при l={LS[jb]}")
    print(f"  10k vs 15k: {eab[jab]:.3e} при l={LS[jab]}")
    print(f"  критерий 1e-4: 10k {'PASS' if ea[ja] <= 1e-4 else 'FAIL'}, "
          f"15k {'PASS' if eb[jb] <= 1e-4 else 'FAIL'}")
    print(f"  G0 5e-4: {'PASS' if eab[jab] <= 5e-4 else 'FAIL'}")
    ok = ok and ea[ja] <= 1e-4 and eb[jb] <= 1e-4 and eab[jab] <= 5e-4
    print("  l: 2,10,30,100,1000,2708  (err n=10k)")
    for ell in (2, 10, 30, 100, 1000, 2708):
        j = int(np.argmin(np.abs(LS - ell)))
        print(f"    l={LS[j]:5d}  ref={ref[j]: .6e}  err10k={ea[j]:.2e}  "
              f"err15k={eb[j]:.2e}")
    old = old_proj(chi, phiw, k_mpc, chi_rec, 10000, 400)
    eo = np.abs(old - ref) / m
    jo = int(np.argmax(eo))
    print(f"  для записи: старая схема n=10k, max err={eo[jo]:.3e} "
          f"при l={LS[jo]}, l=2: {eo[0]:.3e} "
          f"(old={old[0]:.6e}, ref={ref[0]:.6e})")

print("ИТОГ:", "PASS" if ok else "FAIL")
