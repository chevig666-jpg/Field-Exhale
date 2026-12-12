import os
import numpy as np
import cmb11b as M
from scipy.interpolate import CubicSpline
from scipy.special import spherical_jn

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work_20261212")

d = np.load(os.path.join(WORK, "k03_step1_source.npz"))
s = {k[2:]: d[k] for k in d.files}
bg = M.Bg(os.path.join(M.RUN, "cmb_bg_family_m09_dc006_ai1e8.npz"))
M.set_h0(M.bg_h(bg))
k = 0.3 / M.h0()

chi = np.asarray(s["eta0"] - s["eta"])
order = np.argsort(chi)
chi = chi[order]
S = np.asarray(s["S"])[order]
cu = np.linspace(chi[0], chi[-1], 10000)
Su = CubicSpline(chi, S)(cu)
w = np.zeros_like(cu)
w[1:-1] = 0.5 * (cu[2:] - cu[:-2])
w[0] = 0.5 * (cu[1] - cu[0])
w[-1] = 0.5 * (cu[-1] - cu[-2])
x = k * cu
ls = np.arange(2, 1501)
THs = np.empty(len(ls))
THc = np.empty(len(ls))
for start in range(0, len(ls), 64):
    part = ls[start:start + 64]
    J = spherical_jn(part[:, None].astype(float), x[None, :])
    THs[start:start + len(part)] = J @ (Su * w)
    THc[start:start + len(part)] = J @ w

w10 = np.load(os.path.join(WORK, "k03_step1_n10.npz"))
v3 = np.load(os.path.join(M.RUN, "cmb11b_cl_project71_v3_20261212.npz"))
a = THs
b = v3["TH"][2266][:len(ls)]
print("sanity S projection vs saved n10: max %.3e" % np.max(np.abs(a - w10["th"][:len(ls)])), flush=True)

for lo, hi in ((2, 30), (30, 500), (501, 1500)):
    m = (ls >= lo) & (ls <= hi)
    y = b[m] - a[m]
    X = np.column_stack([THc[m], np.ones(m.sum()), a[m]])
    coef, res, *_ = np.linalg.lstsq(X, y, rcond=None)
    pred = X @ coef
    print("band %d-%d: const %.3e  offset %.2e  amp %.3e  rms before %.3e after %.3e"
          % (lo, hi, coef[0], coef[1], coef[2],
             np.sqrt(np.mean(y**2)), np.sqrt(np.mean((y - pred)**2))), flush=True)
    print("   const/k = %.3e  (1/k = %.3e)" % (coef[0] / k, 1.0 / k), flush=True)
