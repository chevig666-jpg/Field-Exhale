import os
import numpy as np
import cmb11b as M

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work_20261212")

d = np.load(os.path.join(WORK, "k03_step1_source.npz"))
s = {k[2:]: d[k] for k in d.files}
bg = M.Bg(os.path.join(M.RUN, "cmb_bg_family_m09_dc006_ai1e8.npz"))
M.set_h0(M.bg_h(bg))
M.A_TC = 4.999750012499375e-05
k = 0.3 / M.h0()

th40 = M.theta_l_uniform(s, 1500, k, n_uniform=40000)
eh40 = M.E_l_uniform(s, 1500, k, n_uniform=40000)
np.savez(os.path.join(WORK, "k03_step1_n40.npz"), th=th40, eh=eh40)

n10 = np.load(os.path.join(WORK, "k03_step1_n10.npz"))
n20 = np.load(os.path.join(WORK, "k03_step1_n20.npz"))
for name, a, b, c in (("TH", n10["th"], n20["th"], th40),
                      ("EH", n10["eh"], n20["eh"], eh40)):
    n = min(len(a), len(b), len(c))
    a, b, c = a[:n], b[:n], c[:n]
    ls = np.arange(2, 2 + n)
    d1020 = b / a - 1.0
    d2040 = c / b - 1.0
    m = (ls >= 30) & (ls <= 1500)
    A = float(np.max(np.abs(a[m])))
    for l in (30, 513, 775, 1500):
        i = l - 2
        w = np.max(np.abs(a[max(0, i - 14):i + 11]))
        print("%s l=%4d f/A_loc %.2e  d1020 %+.3e  d2040 %+.3e  ratio %6.2f"
              % (name, l, abs(a[i]) / w, d1020[i], d2040[i],
                 abs(d1020[i]) / max(abs(d2040[i]), 1e-30)), flush=True)
    j = int(np.argmax(np.where(m, np.abs(d1020), -1)))
    print("%s global worst d1020 %+.3e at l=%d  d2040 %+.3e  ratio %.2f"
          % (name, d1020[j], ls[j], d2040[j],
             abs(d1020[j]) / max(abs(d2040[j]), 1e-30)), flush=True)
