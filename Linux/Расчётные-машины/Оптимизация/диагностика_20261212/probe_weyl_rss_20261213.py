"""Пик RSS одного блока weyl_from_profile на n=200k при высоких l.

Проверяет гипотезу «прогон G0(k=0,3) убит по памяти на l≈1322»:
считает ровно те же l, что шли следующим блоком, и печатает ru_maxrss.
"""
import resource
import sys
import time
from pathlib import Path

import numpy as np
from scipy.special import spherical_jn

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M

HERE = Path(__file__).resolve().parent
M.set_h0(M.bg_h(M.Bg(str(Path(M.RUN) / "cmb_bg_stage1_planck.npz"))))
d = np.load(HERE / "weyl_profile_k02_k03_20261213.npz")
chi = d["chi_0.3"]
phiw = d["phiw_0.3"]
chi_rec = float(d["chirec_0.3"])
k = 0.3 / M.h0()
n = 200000
n_log = 400

chi_s = np.sort(chi)
phi_s = phiw[np.argsort(chi)]
chi_lo = float(chi_s[0])
n_hi = n - n_log + 1
dln = np.log(1000.0) / (n_log - 1.0)
chi_split = min(chi_rec / (dln * (n_hi - 1) + 1.0), 0.5 * chi_rec)
chi_split = max(chi_split, chi_lo * 1.001)
keep = (chi_s >= chi_lo) & (chi_s <= chi_rec)
from scipy.interpolate import CubicSpline
sp = CubicSpline(chi_s[keep], phi_s[keep])
cu = np.concatenate([
    np.geomspace(chi_split * 1e-3, chi_split, n_log),
    np.linspace(chi_split, chi_rec, n_hi)[1:]])
pw = sp(np.clip(cu, chi_lo, chi_rec))
src = -2.0 * (chi_rec - cu) / (chi_rec * cu) * pw
w = np.zeros_like(cu)
w[1:-1] = 0.5 * (cu[2:] - cu[:-2])
w[0] = 0.5 * (cu[1] - cu[0])
w[-1] = 0.5 * (cu[-1] - cu[-2])
f = src * w
x = k * cu
del chi, phiw, chi_s, phi_s, keep, sp, cu, pw, src, w

print(f"x_max={x[-1]:.0f}, n={len(x)}, chi_split={chi_split:.3e}", flush=True)
for l in [int(a) for a in sys.argv[1:]] or [1322, 1400, 1600, 2000, 2708]:
    t = time.time()
    J = spherical_jn(np.array([float(l)])[:, None], x[None, :])
    val = (J @ f)[0]
    dt = time.time() - t
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
    print(f"l={l:5d} val={val: .3e} time={dt:6.2f}s peakRSS={peak:7.1f}MB "
          f"J={J.nbytes/1e6:.1f}MB", flush=True)
    del J
