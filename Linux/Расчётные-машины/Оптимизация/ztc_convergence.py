"""Convergence probe at the production k: z_tc = 20000, 40000, 80000.

Recomputes the production point (index 939, k = 0.09994169155724478 Mpc^-1)
at z_tc = 20000 as a code check, then measures the smoothed Theta_l^2 change
for 20000 -> 40000 -> 80000.  Successive differences are printed so the
convergence order can be read off directly:

    1/z_tc   -> d1/d2 = 2
    1/z_tc^2 -> d1/d2 = 4

No CAMB comparison here: the full-run band table already gives the absolute
residual, and a single-k CAMB transfer sits on its own q grid (phase error).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import sys
import time
from pathlib import Path

import numpy as np

OPT = '/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация'
sys.path.insert(0, OPT)
import cmb11b as M
from diag_total import bf_bg

RUN = Path(M.RUN)
NPZ20 = RUN / 'cmb11b_cl_stage1_planck_khybrid_lowk_ztc20k.npz'
NPZOLD = RUN / 'old_cl.npz'
OUT = (Path(__file__).resolve().parents[2]
       / 'Данные-КМВ' / 'ztc_convergence_20261208.npz')
INDEX = 939

d20 = np.load(NPZ20)
dold = np.load(NPZOLD)
k_mpc = float(d20['ks'][INDEX])
k = k_mpc / M.H0_MPC
th_prod = np.asarray(d20['TH'][INDEX])
th_old = np.asarray(dold['TH'][INDEX])
print(f'index {INDEX}, k={k_mpc!r} Mpc^-1 = {k:.6f} H0', flush=True)

b = bf_bg(str(RUN / 'cmb_bg_stage1_planck.npz'))
N = M.make_grid()


def run(ztc):
    M.A_TC = 1.0 / (1.0 + ztc)
    t0 = time.time()
    st = M.solve_k(k, b, N)
    s = M.source_grid(k, st, b, N)
    th = np.asarray(M.theta_l_uniform(s, 1500, k, n_uniform=10000))
    return th, time.time() - t0


def smooth_power(th, sigma=12):
    p = th ** 2
    n = int(6 * sigma)
    x = np.arange(-n, n + 1)
    w = np.exp(-0.5 * (x / sigma) ** 2)
    w /= w.sum()
    return np.convolve(p, w, mode='same')


LS = np.arange(2, 1501)
BANDS = [(800, 1200), (1200, 1400), (1400, 1500)]


def band_slice(lo, hi):
    return slice(lo - 2, hi - 2)


def report(name_a, pa, name_b, pb):
    r = 100.0 * (pb / pa - 1.0)
    print(f'\n{name_b} vs {name_a}: smoothed Theta_l^2, percent', flush=True)
    for L in (800, 900, 1000, 1100, 1200, 1300, 1400, 1500):
        print(f'   l={L}: {r[L - 2]:+.4f}%', flush=True)
    for lo, hi in BANDS:
        s = band_slice(lo, hi)
        print(f'   band {lo}-{hi}: median {np.median(r[s]):+.4f}%  '
              f'min {r[s].min():+.4f}%  max {r[s].max():+.4f}%', flush=True)
    return r


print('\nz_tc=20000 (recompute of the production point)', flush=True)
th20, t20 = run(20000)
diff = th20 - th_prod
print(f'   time {t20:.1f}s; vs production TH: '
      f'max|d|/max|TH|={np.max(np.abs(diff)) / np.max(np.abs(th_prod)):.3e}  '
      f'rms|d|/rms|TH|={np.sqrt(np.mean(diff ** 2)) / np.sqrt(np.mean(th_prod ** 2)):.3e}',
      flush=True)

print('\nz_tc=40000', flush=True)
th40, t40 = run(40000)
print(f'   time {t40:.1f}s', flush=True)

print('\nz_tc=80000', flush=True)
th80, t80 = run(80000)
print(f'   time {t80:.1f}s', flush=True)

p0 = smooth_power(th_old)
p20 = smooth_power(th_prod)
p40 = smooth_power(th40)
p80 = smooth_power(th80)

r0 = report('5000 (old_cl)', p0, '20000 (production)', p20)
r1 = report('20000', p20, '40000', p40)
r2 = report('40000', p40, '80000', p80)

print('\nSuccessive differences (band medians, percent of the lower-z power):', flush=True)
for lo, hi in BANDS:
    s = band_slice(lo, hi)
    d1 = np.median(100.0 * (p20[s] - p40[s]) / p20[s])
    d2 = np.median(100.0 * (p40[s] - p80[s]) / p40[s])
    print(f'   band {lo}-{hi}: 20000-40000 {d1:+.4f}%  40000-80000 {d2:+.4f}%  '
          f'd1/d2 {d1 / d2 if d2 != 0 else np.nan:+.2f}', flush=True)

print('\nOne-over-z extrapolation P = P_inf + A/z (three points, band medians):', flush=True)
for lo, hi in BANDS:
    s = band_slice(lo, hi)
    z = np.array([1.0 / 20000.0, 1.0 / 40000.0, 1.0 / 80000.0])
    y = np.array([np.median(p20[s]), np.median(p40[s]), np.median(p80[s])])
    coef = np.polyfit(z, y, 1)
    pinf = coef[1]
    print(f'   band {lo}-{hi}: P_inf/P_20000-1 {100.0 * (pinf / y[0] - 1.0):+.4f}%',
          flush=True)

np.savez(OUT, k=k_mpc, th_5000=th_old, th_20000=th_prod,
         th_20000_recomputed=th20, th_40000=th40, th_80000=th80,
         t_20000=t20, t_40000=t40, t_80000=t80)
print(f'\nsaved: {OUT}', flush=True)
