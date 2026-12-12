"""Сверка истинной алгебры 71 строки со свободной формой и чекпоинтом.

Строки 87–89 алгебраически не считаются (детерминированный отказ шага
Radau, done=False); для них в V4 остаются свободные значения — так же,
как в V3. Отказ фиксируется в отчёте, а не подменяется числом.
"""
import glob
import json
import os
import re
import numpy as np

D = "/root/Field-Exhale/Linux/Данные-КМВ/"
ET = D + "etalon_20261212/"
CK = D + "cmb11b_checkpoint_recover_k03_20261211.npz"
V3 = D + "cmb11b_cl_project71_v3_20261212.npz"

ck = np.load(CK)
ks = ck["ks"]
TH0, EH0 = ck["TH"], ck["EH"]


def rel(a, b):
    m = np.abs(b) > 1e-6 * np.max(np.abs(b))
    if not m.any():
        return float("nan"), -1
    d = np.where(m, np.abs(a - b) / np.abs(b), 0.0)
    j = int(np.argmax(d))
    return float(d[j]), j + 2


def load_dir(path):
    out = {}
    for f in glob.glob(os.path.join(path, "alg_*.npz")):
        m = re.match(r"alg_(\d+)\.npz$", os.path.basename(f))
        if m:
            d = np.load(f)
            out[int(m.group(1))] = (d["TH"], d["EH"])
    return out


alg = load_dir(ET + "alg_fresh")
free = load_dir(ET + "alg71")
rows_idx = list(range(19, 90))
missing = [i for i in rows_idx if i not in alg]

rows = []
for i in rows_idx:
    if i in alg:
        thf, thl = rel(alg[i][0], free[i][0])
        ehf, ehl = rel(alg[i][1], free[i][1])
        rows.append(dict(
            idx=i, status="alg",
            th_alg_free=thf, th_l=thl,
            eh_alg_free=ehf, eh_l=ehl,
            th_alg_ck=rel(alg[i][0], TH0[i])[0],
            eh_alg_ck=rel(alg[i][1], EH0[i])[0],
        ))
    else:
        rows.append(dict(idx=i, status="excluded_done_false"))

print(f"строк: {len(rows)}, алгебра: {len(alg)}, отказов: {len(missing)}")

band = dict(A=[], B=[], C=[])
for r in rows:
    if r["status"] != "alg":
        continue
    d = max(r["th_alg_free"], r["eh_alg_free"])
    key = "A" if d <= 1e-3 else ("B" if d <= 1e-2 else "C")
    band[key].append((r["idx"], d))
for k in ("A", "B", "C"):
    print(f"полоса {k}: {len(band[k])} строк", 
          f"max {max([d for _, d in band[k]]):.2e}" if band[k] else "")
    if k != "A":
        print("  ", [(i, f"{d:.2e}") for i, d in band[k]])

for key in ("th_alg_free", "eh_alg_free", "th_alg_ck", "eh_alg_ck"):
    v = np.array([r[key] for r in rows if r["status"] == "alg"])
    j = int(np.argmax(v))
    ids = [r["idx"] for r in rows if r["status"] == "alg"]
    print(f"{key}: median {np.median(v):.2e} max {v.max():.2e} (idx {ids[j]})")

# V4: основа — свободные значения alg71 (так собран V3), поверх — алгебра,
# где она посчитана. Строки 87–89 остаются свободными, как в V3.
A_S, NS, K0, T_CMB_UK = 2.1e-9, 0.965, 0.05, 2.7255e6
LMAX = 1500
ls = np.arange(2, LMAX + 1)
base = (ks / K0)[:, None] ** (NS - 1.0)
pref = (16.0 * np.pi / 9.0) * A_S
ctnorm = (ls - 1.0) * ls * (ls + 1.0) * (ls + 2.0)

TH = TH0.copy()
EH = EH0.copy()
for i in free:
    if 19 <= i <= 89:
        TH[i], EH[i] = free[i]
TH_BASE, EH_BASE = TH.copy(), EH.copy()
for i in alg:
    TH[i], EH[i] = alg[i]


def cl(th, eh):
    tt = pref * np.trapezoid(th ** 2 * base, x=np.log(ks), axis=0)
    ee = pref * np.trapezoid((eh * np.sqrt(ctnorm)[None, :]) ** 2 * base,
                             x=np.log(ks), axis=0)
    te = pref * np.trapezoid(th * eh * np.sqrt(ctnorm)[None, :] * base,
                             x=np.log(ks), axis=0)
    return tt * T_CMB_UK ** 2, ee * T_CMB_UK ** 2, te * T_CMB_UK ** 2


v4 = cl(TH, EH)
v3d = np.load(V3)
v3 = (v3d["Cl_uK2"], v3d["Cl_EE_uK2"], v3d["Cl_TE_uK2"])


def rel_cl(a, b):
    m = np.abs(b) > 1e-6 * np.max(np.abs(b))
    d = np.abs(a[m] - b[m]) / np.abs(b[m])
    j = int(np.argmax(d))
    return float(d[j]), int(ls[m][j])


base_cl = cl(TH_BASE, EH_BASE)
print("свободная база (V3) воспроизведена:",
      {t: rel_cl(a, b)[0] for t, a, b in zip(("TT", "EE", "TE"),
                                             base_cl, v3)})

out = {}
for tag, a, b in zip(("TT", "EE", "TE"), v4, v3):
    dmax, lmax = rel_cl(a, b)
    out[tag] = dict(max=dmax, lmax=lmax,
                    at4=float(abs(a[ls == 4][0] - b[ls == 4][0]) /
                              abs(b[ls == 4][0])))
print("V4 vs V3 C_l:", json.dumps(out, indent=1))

cuts = {"full": np.ones_like(ls, bool), "l<=10": ls <= 10,
        "l>10": ls > 10}
cut_out = {}
for cname, cm in cuts.items():
    cut_out[cname] = {}
    for tag, a, b in zip(("TT", "EE", "TE"), v4, v3):
        m = cm & (np.abs(b) > 1e-6 * np.max(np.abs(b)))
        d = np.abs(a[m] - b[m]) / np.abs(b[m])
        j = int(np.argmax(d))
        cut_out[cname][tag] = dict(max=float(d[j]), lmax=int(ls[m][j]))
print("V4 vs V3 по разрезам:", json.dumps(cut_out, indent=1))

# Построчно: замена только одной строки в свободной базе; вклад строки
# в полный C_l аддитивен по квадратурным весам.
per_row = []
for i in alg:
    ti, ei = TH_BASE.copy(), EH_BASE.copy()
    ti[i], ei[i] = alg[i]
    ci = cl(ti, ei)
    best, best_l, best_tag = 0.0, -1, ""
    for tag, a, b in zip(("TT", "EE", "TE"), ci, v3):
        d, l = rel_cl(a, b)
        if d > best:
            best, best_l, best_tag = d, l, tag
    per_row.append(dict(idx=i, cl_max=best, l=best_l, tag=best_tag,
                        band="A" if best <= 1e-3 else
                             ("B" if best <= 1e-2 else "C")))
for k in "ABC":
    rr = [r for r in per_row if r["band"] == k]
    print(f"C_l по строкам, полоса {k}: {len(rr)}",
          f"max {max(r['cl_max'] for r in rr):.2e}" if rr else "")
    if k != "A":
        print("  ", [(r["idx"], f"{r['cl_max']:.2e}", r["tag"], r["l"])
                     for r in rr])
print("топ-5 по C_l:",
      [(r["idx"], f"{r['cl_max']:.2e}", r["tag"], r["l"])
       for r in sorted(per_row, key=lambda r: -r["cl_max"])[:5]])

json.dump(dict(rows=rows, missing=missing,
               bands={k: len(v) for k, v in band.items()},
               band_max={k: (max([d for _, d in v]) if v else None)
                         for k, v in band.items()},
               cl_bands={k: len([r for r in per_row if r["band"] == k])
                         for k in "ABC"},
               cl_band_max={k: (max([r["cl_max"] for r in per_row
                                     if r["band"] == k])
                                if any(r["band"] == k for r in per_row)
                                else None) for k in "ABC"},
               per_row_cl=per_row,
               v4_vs_v3=out,
               v4_vs_v3_cuts=cut_out),
          open(ET + "alg_fresh_71_compare.json", "w"), indent=1)
print("saved", ET + "alg_fresh_71_compare.json")
