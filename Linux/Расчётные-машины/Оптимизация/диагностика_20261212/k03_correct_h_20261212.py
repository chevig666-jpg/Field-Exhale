import time, os
import numpy as np
import cmb11b as M
from diag_total import bf_bg

BG = os.path.join(M.RUN, "cmb_bg_family_m09_dc006_ai1e8.npz")
V3 = os.path.join(M.RUN, "cmb11b_cl_project71_v3_20261212.npz")

bg = bf_bg(BG)
h = float(np.load(BG)["h"])
M.H0_MPC = 100.0 * h / 299792.458
M.A_TC = 4.999750012499375e-05
N = M.make_grid()
k = 0.3 / M.H0_MPC
print("h %.6f  H0_MPC %.10e  k %.6f" % (h, M.H0_MPC, k), flush=True)

t = time.time()
Y = M.solve_k(k, bg, N)
print("ode %.1fs" % (time.time() - t), flush=True)
s = M.source_grid(k, Y, bg, N)

t = time.time()
th10 = M.theta_l_uniform(s, 1500, k, n_uniform=10000)
eh10 = M.E_l_uniform(s, 1500, k, n_uniform=10000)
print("n10 %.1fs" % (time.time() - t), flush=True)

d = np.load(V3)
THv = d["TH"][2266]
EHv = d["EH"][2266]
for name, a, b in (("TH", th10, THv), ("EH", eh10, EHv)):
    m = np.abs(b) > 1e-6 * np.max(np.abs(b))
    r = np.abs(a[m] / b[m] - 1.0)
    ls = np.arange(2, 1501)[m]
    i = int(np.argmax(r))
    print("VALID %s max rel %.3e at l=%d  (n=%d)" % (name, r[i], ls[i], int(m.sum())), flush=True)

t = time.time()
th20 = M.theta_l_uniform(s, 1500, k, n_uniform=20000)
eh20 = M.E_l_uniform(s, 1500, k, n_uniform=20000)
print("n20 %.1fs" % (time.time() - t), flush=True)

for name, a, b in (("TH", th10, th20), ("EH", eh10, eh20)):
    rel = np.abs(b / a - 1.0)
    ls = np.arange(2, 1501)
    bands = [(30, 500), (501, 1500)]
    if name == "EH":
        bands = [(30, 500), (501, 1500)]
    for lo, hi in bands:
        m = (ls >= lo) & (ls <= hi)
        i = int(np.argmax(rel[m]))
        l = int(ls[m][i])
        A = np.max(np.abs(a[lo - 2:hi - 1]))
        absd = abs(b[l - 2] - a[l - 2])
        win = np.max(np.abs(a[max(0, l - 12):l + 11]))
        print("BAND %s %d-%d rel %.3e at l=%d  abs %.3e  abs/A %.3e  f/A_loc %.3e"
              % (name, lo, hi, rel[m][i], l, absd, absd / A, abs(a[l - 2]) / win), flush=True)
    idx = np.argsort(-rel)[:8]
    print("TOP %s:" % name, [(int(ls[i]), float("%.3e" % rel[i]),
                              float("%.3e" % abs(b[i] - a[i])),
                              float("%.3e" % (abs(a[i]) / np.max(np.abs(a)))))
                             for i in idx], flush=True)

t = time.time()
th40 = M.theta_l_uniform(s, 300, k, n_uniform=40000)
eh40 = M.E_l_uniform(s, 100, k, n_uniform=40000)
print("n40 %.1fs" % (time.time() - t), flush=True)

for name, a, b, c in (("TH", th10, th20, th40), ("EH", eh10, eh20, eh40)):
    n = min(len(a), len(b), len(c))
    d1020 = b[:n] / a[:n] - 1.0
    d2040 = c[:n] / b[:n] - 1.0
    ls = np.arange(2, 2 + n)
    m = ls >= 30
    i = int(np.argmax(np.abs(d1020) * m))
    l = int(ls[i])
    print("ORDER %s worst l=%d d1020 %+.3e d2040 %+.3e ratio %.2f"
          % (name, l, d1020[i], d2040[i],
             abs(d1020[i]) / max(abs(d2040[i]), 1e-30)), flush=True)
