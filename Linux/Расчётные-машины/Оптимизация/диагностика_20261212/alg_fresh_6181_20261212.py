"""True fresh algebraic family etalon (canonical module, DOP853+Radau) on rows 61, 81.

The earlier "alg71" run imported the free-Phi module, so it was a free run
with Phi0=1, not an algebraic etalon. This script runs the canonical
algebraic rhs_tc_fam/rhs_full_fam with the same solver settings.
"""
import importlib.util
import json
import sys
import time
import numpy as np

spec = importlib.util.spec_from_file_location(
    "cmb11b_alg",
    "/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

BASE = "/root/Field-Exhale/Linux/Данные-КМВ/"
BG = BASE + "cmb_bg_family_m09_dc006_ai1e8.npz"
REF = BASE + "cmb11b_checkpoint_recover_k03_20261211.npz"
OUT = "/tmp/opencode/alg_fresh"
import os
os.makedirs(OUT, exist_ok=True)

for idx in (61, 81):
    b = M.Bg(BG)
    M.H0_MPC = 100.0 * float(b.d["h"]) / 299792.458
    M.A_START = 1e-6
    M.A_TC = 1.0 / 20001.0
    M.TOL_TC = 1e-10
    M.TOL_FULL = 1e-8
    k = float(np.load(REF)["ks"][idx]) / M.H0_MPC
    N = M.make_grid()
    t0 = time.time()
    Y = M.solve_k(k, b, N)
    ts = time.time() - t0
    s = M.source_grid_fam(k, Y, b, N)
    TH = M.theta_l_uniform(s, 1500, k, n_uniform=10000)
    EH = M.E_l_uniform(s, 1500, k, n_uniform=10000)
    np.savez(os.path.join(OUT, f"alg_{idx:03d}.npz"), idx=idx, k=k,
             TH=TH, EH=EH, solve_s=ts)
    print(json.dumps(dict(idx=idx, solve_s=round(ts, 2))), flush=True)
