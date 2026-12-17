"""Пробные точки dc=0-контроля (17.12.2026): конечность, скорости, отношение к CAMB cs2=1.

Запуск из Linux/Расчётные-машины/Оптимизация:
  python3 диагностика_20261212/p1_разбор_20261217/test_dc000_point.py 0 40 80 87 88 89 1133 2266
Не сохраняет полный PH; полный блок считает cmb-run.yml (dc000_l2708_20261217).
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
OPT = HERE.parents[2]
D = OPT.parents[1] / "Данные-КМВ"
sys.path.insert(0, str(OPT))
import cmb11b as M

bg = M.Bg(str(D / "cmb_bg_family_m09_dc000_ai1e8.npz"))
M.set_h0(M.bg_h(bg))
ks = np.load(OPT / "grid_step1_khybrid_lowk_k03_2267.npy")
ref = np.load(HERE.parent / "dc0_camb_cs2_1.npz", allow_pickle=True)
qs = ref["q"]
Ls = ref["Ls"]
T = ref["T"]
lq = np.log(qs)
N = M.make_grid()
M.LMAX = 120
JAC = M.jac_pattern(M.LMAX, 3)
L_LIST = [2, 3, 5, 10, 30, 50, 100, 150, 300, 500, 1000, 1500, 2000, 2500]

indices = [int(x) for x in sys.argv[1:]] or [0, 40, 80, 87, 88, 89, 1133, 2266]
summary = []
for i in indices:
    k = float(ks[i])
    t = time.time()
    stats = {}
    Y = M.solve_k(k / M.h0(), bg, N, stats=stats,
                  numerical_mode=M.DEFAULT_FAMILY_MODE, jac_sparsity=JAC)
    t1 = time.time()
    src = M.source_grid(k / M.h0(), Y, bg, N)
    phi = M.weyl_l_uniform(src, 2508, k / M.h0(), n_uniform=10000)
    t2 = time.time()
    lk = np.log(k)
    rows = []
    for L in L_LIST:
        j = np.where(Ls == L)[0]
        if len(j) == 0:
            continue
        refv = -1.5 * np.interp(lk, lq, T[2, j[0], :])
        our = phi[L - 2]
        ratio = float(our / refv) if refv != 0 else None
        rows.append((L, float(our), float(refv), ratio))
    finite = bool(np.all(np.isfinite(phi)))
    nz = int(np.count_nonzero(phi))
    line = {
        "idx": i, "k": k, "solve_sec": round(t1 - t, 3),
        "weyl_sec": round(t2 - t1, 3),
        "nfev_tc": stats.get("nfev_tc"), "nfev_full": stats.get("nfev_full"),
        "finite": finite, "n_nonzero_phi": nz, "phi_len": int(len(phi)),
        "ratios": {str(L): ratio for L, _, _, ratio in rows},
    }
    summary.append(line)
    print(f"idx={i} k={k:.9e} solve={t1-t:.2f}s weyl={t2-t1:.2f}s "
          f"stats={stats} finite={finite} nonzero={nz}/{len(phi)}", flush=True)
    for L, our, refv, ratio in rows:
        print(f"  L={L:4d} our={our:+.6e} ref={refv:+.6e} "
              f"ratio={'nan' if ratio is None else '%+.6f' % ratio}", flush=True)
print("JSON " + json.dumps(summary, ensure_ascii=False))
