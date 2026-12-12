import time, os
import numpy as np
import cmb11b as M
from diag_total import bf_bg

BG = os.path.join(M.RUN, "cmb_bg_family_m09_dc006_ai1e8.npz")
V3 = os.path.join(M.RUN, "cmb11b_cl_project71_v3_20261212.npz")
OUT = "/tmp/k03_l2508_arrays.npz"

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
th10 = M.theta_l_uniform(s, 2508, k, n_uniform=10000)
eh10 = M.E_l_uniform(s, 2508, k, n_uniform=10000)
print("n10 %.1fs" % (time.time() - t), flush=True)
t = time.time()
th20 = M.theta_l_uniform(s, 2508, k, n_uniform=20000)
eh20 = M.E_l_uniform(s, 2508, k, n_uniform=20000)
print("n20 %.1fs" % (time.time() - t), flush=True)
np.savez(OUT, th10=th10, th20=th20, eh10=eh10, eh20=eh20)

d = np.load(V3)
for name, a10, ref in (("TH", th10, d["TH"][2266]), ("EH", eh10, d["EH"][2266])):
    n = len(ref)
    m = np.abs(ref) > 1e-3 * np.max(np.abs(ref))
    dd = np.abs(a10[:n] - ref)
    print("VALID %s max|d|/max|ref| %.3e  rel at |ref|>1e-3max %.3e (n=%d)"
          % (name, np.max(dd) / np.max(np.abs(ref)),
             np.max(np.abs(a10[:n][m] / ref[m] - 1.0)), int(m.sum())), flush=True)

for name, a, b, bands in (
        ("TH", th10, th20, [(30, 500), (501, 1500), (1501, 2000), (2001, 2508)]),
        ("EH", eh10, eh20, [(30, 500), (501, 1500), (1501, 1996), (1997, 2508)])):
    ls = np.arange(2, len(a) + 2)
    rel = np.abs(b / a - 1.0)
    for lo, hi in bands:
        m = (ls >= lo) & (ls <= hi)
        idx = np.flatnonzero(m)
        A = np.max(np.abs(a[m]))
        absd = np.abs(b[m] - a[m])
        # local envelope +-12 for the zero rule
        def aloc(l):
            return np.max(np.abs(a[max(0, l - 14):l + 11]))
        nz = [(l, absd[l - 2] / A, rel[l - 2], abs(a[l - 2]) / aloc(l))
              for l in ls[m] if abs(a[l - 2]) >= 1e-3 * aloc(l)]
        zz = [(l, absd[l - 2] / A, rel[l - 2], abs(a[l - 2]) / aloc(l))
              for l in ls[m] if abs(a[l - 2]) < 1e-3 * aloc(l)]
        nz.sort(key=lambda r: -r[2])
        zz.sort(key=lambda r: -r[2])
        ab = int(np.argmax(absd))
        print("BAND %s %d-%d abs/A %.3e at l=%d (rel %.3e, f/A_loc %.2e) | "
              "rel_nonzero %.3e at l=%d (abs/A %.3e) | nzero %d"
              % (name, lo, hi, absd[ab] / A, int(ls[m][ab]), rel[m][ab],
                 abs(a[ls[m][ab] - 2]) / aloc(int(ls[m][ab])),
                 nz[0][2] if nz else float("nan"), nz[0][0] if nz else -1,
                 nz[0][1] if nz else float("nan"), len(zz)), flush=True)
        if zz:
            print("   worst zero %s l=%d rel %.3e f/A_loc %.2e"
                  % (name, zz[0][0], zz[0][2], zz[0][3]), flush=True)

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
    print("ORDER %s l=%d d1020 %+.3e d2040 %+.3e ratio %.2f"
          % (name, l, d1020[i], d2040[i],
             abs(d1020[i]) / max(abs(d2040[i]), 1e-30)), flush=True)
