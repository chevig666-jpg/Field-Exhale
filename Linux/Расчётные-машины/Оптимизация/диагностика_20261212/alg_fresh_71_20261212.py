"""True fresh algebraic etalon on all 71 crossing rows.

Canonical module (algebraic metric_fam), DOP853+Radau, same tolerances as
the free run.  The earlier alg71 run imported the free-Phi module and is
therefore not an algebraic etalon; this run fixes the test as declared.
"""
import importlib.util
import json
import os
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
OUT = ("/root/Field-Exhale/Linux/Данные-КМВ/etalon_20261212/"
       "alg_fresh")
os.makedirs(OUT, exist_ok=True)

b = M.Bg(BG)
M.H0_MPC = 100.0 * float(b.d["h"]) / 299792.458
M.A_START = 1e-6
M.A_TC = 1.0 / 20001.0
M.TOL_TC = 1e-10
M.TOL_FULL = 1e-8
ks = np.load(REF)["ks"]

for idx in range(19, 90):
    path = os.path.join(OUT, f"alg_{idx:03d}.npz")
    if os.path.exists(path):
        print(json.dumps(dict(idx=idx, skipped=True)), flush=True)
        continue
    k = float(ks[idx]) / M.H0_MPC
    N = M.make_grid()
    t0 = time.time()
    try:
        Y = M.solve_k(k, b, N)
        s = M.source_grid_fam(k, Y, b, N)
        TH = M.theta_l_uniform(s, 1500, k, n_uniform=10000)
        EH = M.E_l_uniform(s, 1500, k, n_uniform=10000)
        np.savez(path, idx=idx, k=k, TH=TH, EH=EH, solve_s=time.time() - t0)
        print(json.dumps(dict(idx=idx, solve_s=round(time.time() - t0, 2),
                              done=True)), flush=True)
    except Exception as exc:
        print(json.dumps(dict(idx=idx, done=False, error=repr(exc))),
              flush=True)
