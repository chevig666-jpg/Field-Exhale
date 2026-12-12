import os
import numpy as np
import cmb11b as M

WORK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "work_20261212")
V3 = os.path.join(M.RUN, "cmb11b_cl_project71_v3_20261212.npz")

d = np.load(os.path.join(WORK, "k03_step1_source.npz"))
s = {k[2:]: d[k] for k in d.files}
n10 = np.load(os.path.join(WORK, "k03_step1_n10.npz"))
th10, eh10 = n10["th"], n10["eh"]

bg = M.Bg(os.path.join(M.RUN, "cmb_bg_family_m09_dc006_ai1e8.npz"))
M.set_h0(M.bg_h(bg))
M.A_TC = 4.999750012499375e-05
k = 0.3 / M.h0()

th20 = M.theta_l_uniform(s, 1500, k, n_uniform=20000)
eh20 = M.E_l_uniform(s, 1500, k, n_uniform=20000)
np.savez(os.path.join(WORK, "k03_step2_n20.npz"), th=th20, eh=eh20)

for name, a, b in (("TH", th10, th20), ("EH", eh10, eh20)):
    ls = np.arange(2, len(a) + 2)
    rel = np.abs(b / a - 1.0)
    print("== %s" % name, flush=True)
    for lo, hi in ((30, 500), (501, 1500)):
        m = (ls >= lo) & (ls <= hi)
        idx = np.flatnonzero(m)
        A = np.max(np.abs(a[m]))
        absd = np.abs(b[m] - a[m])

        def aloc(l):
            return np.max(np.abs(a[max(0, l - 14):l + 11]))

        nz = [(int(l), float(absd[l - 2] / A), float(rel[l - 2]),
               float(abs(a[l - 2]) / aloc(int(l))))
              for l in ls[m] if abs(a[l - 2]) >= 1e-3 * aloc(int(l))]
        zz = [(int(l), float(absd[l - 2] / A), float(rel[l - 2]),
               float(abs(a[l - 2]) / aloc(int(l))))
              for l in ls[m] if abs(a[l - 2]) < 1e-3 * aloc(int(l))]
        nz.sort(key=lambda r: -r[2])
        zz.sort(key=lambda r: -r[2])
        i = int(np.argmax(absd))
        l_abs = int(ls[m][i])
        print(" band %d-%d: abs/A %.3e at l=%d (rel %.3e, f/A_loc %.2e)"
              % (lo, hi, absd[i] / A, l_abs, rel[m][i],
                 abs(a[l_abs - 2]) / aloc(l_abs)), flush=True)
        if nz:
            print("   worst non-zero rel %.3e at l=%d, abs/A %.3e, f/A_loc %.2e"
                  % (nz[0][2], nz[0][0], nz[0][1], nz[0][3]), flush=True)
        if zz:
            print("   worst zero      rel %.3e at l=%d, abs/A %.3e, f/A_loc %.2e"
                  % (zz[0][2], zz[0][0], zz[0][1], zz[0][3]), flush=True)
        print("   n zero %d of %d" % (len(zz), len(idx)), flush=True)
