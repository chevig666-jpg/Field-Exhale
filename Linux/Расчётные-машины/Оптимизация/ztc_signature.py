"""Validate the z_tc test against the production point, then measure z=20000.

Runs at the exact production k (k=0.09994169155724478) with the production
A_TC=1/5000 first; Theta_l must reproduce the stored TH row.  Then reruns the
same k with z_tc=20000 and reports the smoothed power change.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import sys
import time
from pathlib import Path

import numpy as np

OPT = '/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация'
sys.path.insert(0, OPT)
import cmb11b as M
from diag_total import bf_bg

npz = Path(M.RUN) / 'cmb11b_cl_stage1_planck_khybrid_lowk.npz'
d = np.load(npz)
ks = d['ks']
i = int(np.argmin(np.abs(ks - 0.1)))
k_mpc = float(ks[i])
k = k_mpc / M.H0_MPC
print(f'production index {i}, k={k_mpc!r}', flush=True)

b = bf_bg(str(Path(M.RUN) / 'cmb_bg_stage1_planck.npz'))
N = M.make_grid()


def run(ztc, atc=None):
    if atc is None:
        M.A_TC = 1.0 / (1.0 + ztc)
    else:
        M.A_TC = atc
    t0 = time.time()
    st = M.solve_k(k, b, N)
    s = M.source_grid(k, st, b, N)
    th = M.theta_l_uniform(s, 1500, k, n_uniform=10000)
    return np.asarray(th), time.time() - t0


th0, t0 = run(5000, atc=1.0 / 5000.0)
print(f'baseline A_TC=1/5000: {t0:.1f}s', flush=True)
prod = np.asarray(d['TH'][i])
diff = th0 - prod
print(f'vs production TH: max|d|={np.max(np.abs(diff)):.3e}  '
      f'max|d|/max|TH|={np.max(np.abs(diff))/np.max(np.abs(prod)):.3e}  '
      f'rms|d|/rms|TH|={np.sqrt(np.mean(diff**2))/np.sqrt(np.mean(prod**2)):.3e}',
      flush=True)

th1, t1 = run(20000)
print(f'z_tc=20000: {t1:.1f}s', flush=True)


def smooth_power(th, sigma=12):
    p = th ** 2
    n = int(6 * sigma)
    x = np.arange(-n, n + 1)
    w = np.exp(-0.5 * (x / sigma) ** 2)
    w /= w.sum()
    return np.convolve(p, w, mode='same')


pb = smooth_power(th0)
pz = smooth_power(th1)
print('smoothed Theta_l^2 change vs z_tc=5000 (percent):', flush=True)
for L in (800, 900, 1000, 1100, 1200, 1300, 1400, 1500):
    j = L - 2
    print(f'   l={L}: {100*(pz[j]/pb[j]-1):+.3f}%', flush=True)
band = slice(800 - 2, 1501 - 2)
r = 100 * (pz[band] / pb[band] - 1)
print(f'band 800-1500: min {r.min():+.3f}%  max {r.max():+.3f}%  '
      f'mean {r.mean():+.3f}%', flush=True)

Path('/tmp/opencode/run').mkdir(parents=True, exist_ok=True)
np.savez('/tmp/opencode/run/ztc_prodpoint.npz', k=k_mpc, th_5000=th0,
         th_20000=th1, th_prod=prod)
print('saved: /tmp/opencode/run/ztc_prodpoint.npz', flush=True)
