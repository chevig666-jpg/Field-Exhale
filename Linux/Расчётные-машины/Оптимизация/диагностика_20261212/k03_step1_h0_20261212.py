import time, os
import numpy as np
import cmb11b as M
from diag_total import bf_bg

WORK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "work_20261212")
os.makedirs(WORK, exist_ok=True)
BG = os.path.join(M.RUN, "cmb_bg_family_m09_dc006_ai1e8.npz")
V3 = os.path.join(M.RUN, "cmb11b_cl_project71_v3_20261212.npz")

bg = bf_bg(BG)
M.set_h0(M.bg_h(bg))
M.A_TC = 4.999750012499375e-05
N = M.make_grid()
k = 0.3 / M.h0()
print("h %.6f  k %.6f" % (M.h0() * 299792.458 / 100.0, k), flush=True)

t = time.time()
Y = M.solve_k(k, bg, N)
print("ode %.1fs" % (time.time() - t), flush=True)
s = M.source_grid(k, Y, bg, N)

t = time.time()
th = M.theta_l_uniform(s, 1500, k, n_uniform=10000)
eh = M.E_l_uniform(s, 1500, k, n_uniform=10000)
print("n10 %.1fs" % (time.time() - t), flush=True)

src = {"s_" + key: np.asarray(val) for key, val in s.items()}
np.savez(os.path.join(WORK, "k03_step1_source.npz"), **src)
np.savez(os.path.join(WORK, "k03_step1_n10.npz"), th=th, eh=eh)
print("saved", len(src), "source arrays", flush=True)

d = np.load(V3)
for name, a, ref in (("TH", th, d["TH"][2266]), ("EH", eh, d["EH"][2266])):
    n = min(len(a), len(ref))
    a = a[:n]; ref = ref[:n]
    dd = np.abs(a - ref)
    print("ABS %s  max|d| %.3e  max|ref| %.3e  max|d|/max|ref| %.3e"
          % (name, np.max(dd), np.max(np.abs(ref)),
             np.max(dd) / np.max(np.abs(ref))), flush=True)
    for lo, hi in ((2, 30), (30, 500), (501, 1500)):
        m = slice(lo - 2, hi - 1)
        print("  band %d-%d  max|d|/max|ref| %.3e"
              % (lo, hi, np.max(dd[m]) / np.max(np.abs(ref))), flush=True)
