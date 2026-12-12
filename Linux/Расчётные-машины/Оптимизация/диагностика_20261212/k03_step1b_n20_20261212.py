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

n10 = np.load(os.path.join(WORK, "k03_step1_n10.npz"))
th10, eh10 = n10["th"], n10["eh"]

th20 = M.theta_l_uniform(s, 1500, k, n_uniform=20000)
eh20 = M.E_l_uniform(s, 1500, k, n_uniform=20000)
np.savez(os.path.join(WORK, "k03_step1_n20.npz"), th=th20, eh=eh20)

v3 = np.load(os.path.join(M.RUN, "cmb11b_cl_project71_v3_20261212.npz"))
for name, a10, a20, ref in (("TH", th10, th20, v3["TH"][2266]),
                            ("EH", eh10, eh20, v3["EH"][2266])):
    n = min(len(a10), len(a20), len(ref))
    a10, a20, ref = a10[:n], a20[:n], ref[:n]
    ls = np.arange(2, 2 + n)
    m = (ls >= 501) & (ls <= 1500)
    for tag, x in (("10k", a10), ("20k", a20)):
        xx, rr = x[m], ref[m]
        A = float((xx * rr).sum() / (rr * rr).sum())
        r = xx * A - rr
        print("%s %s vs V3: A=%.6f  rms(A*x-ref)/rms(ref)=%.3e  corr=%.6f"
              % (name, tag, A, float(np.sqrt(np.mean(r**2)) / np.sqrt(np.mean(rr**2))),
                 float(np.corrcoef(xx, rr)[0, 1])), flush=True)
    ratio = a20[m] / a10[m] - 1.0
    print("%s 20k/10k: mean %+.3e  rms %.3e  max %.3e"
          % (name, float(ratio.mean()), float(np.sqrt(np.mean(ratio**2))),
             float(np.max(np.abs(ratio)))), flush=True)
