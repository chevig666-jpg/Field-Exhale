"""Compare the true algebraic 71-row etalon with free and checkpoint.

Run after alg_fresh_71_20261212.py finishes.
"""
import glob
import json
import os
import re
import numpy as np

BASE = "/root/Field-Exhale/Linux/Данные-КМВ/"
CK = BASE + "cmb11b_checkpoint_recover_k03_20261211.npz"
V3 = BASE + "cmb11b_cl_project71_v3_20261212.npz"
ALG = "/tmp/opencode/alg_fresh"
FREE = "/tmp/opencode/cl_free_proj_71"

ck = np.load(CK)
ks = ck["ks"]
TH0, EH0 = ck["TH"], ck["EH"]


def rel(a, b):
    m = np.abs(b) > 1e-6 * np.max(np.abs(b))
    return float(np.max(np.abs(a[m] - b[m]) / np.abs(b[m])))


def load_dir(path, prefix):
    out = {}
    for f in glob.glob(os.path.join(path, prefix + "_*.npz")):
        name = os.path.basename(f)
        m = re.match(prefix + r"_(\d+)(_.*)?\.npz$", name)
        if not m or m.group(2):
            continue
        d = np.load(f)
        out[int(m.group(1))] = (d["TH"], d["EH"])
    return out


alg = load_dir(ALG, "alg")
free = load_dir(FREE, "row")
idx = sorted(set(alg) & set(free))
print(f"rows: {len(idx)}")

rows = []
for i in idx:
    rows.append(dict(
        idx=i,
        th_alg_free=rel(alg[i][0], free[i][0]),
        eh_alg_free=rel(alg[i][1], free[i][1]),
        th_alg_ck=rel(alg[i][0], TH0[i]),
        eh_alg_ck=rel(alg[i][1], EH0[i]),
    ))

for key in ("th_alg_free", "eh_alg_free", "th_alg_ck", "eh_alg_ck"):
    v = np.array([r[key] for r in rows])
    j = int(np.argmax(v))
    print(f"{key}: median {np.median(v):.2e} max {v.max():.2e} "
          f"(idx {rows[j]['idx']})")
    print("  >1e-3:", [(r["idx"], float(f"{r[key]:.3e}")) for r in rows
                       if r[key] > 1e-3])

# V4: canonical + all crossing rows from the true algebraic etalon.
A_S, NS, K0, T_CMB_UK = 2.1e-9, 0.965, 0.05, 2.7255e6
LMAX = 1500
ls = np.arange(2, LMAX + 1)
base = (ks / K0)[:, None] ** (NS - 1.0)
pref = (16.0 * np.pi / 9.0) * A_S
ctnorm = (ls - 1.0) * ls * (ls + 1.0) * (ls + 2.0)

TH = TH0.copy()
EH = EH0.copy()
for i in idx:
    TH[i], EH[i] = alg[i]

def cl(th, eh):
    tt = pref * np.trapezoid(th ** 2 * base, x=np.log(ks), axis=0)
    ee = pref * np.trapezoid((eh * np.sqrt(ctnorm)[None, :]) ** 2 * base,
                             x=np.log(ks), axis=0)
    te = pref * np.trapezoid(th * eh * np.sqrt(ctnorm)[None, :] * base,
                             x=np.log(ks), axis=0)
    return tt * T_CMB_UK ** 2, ee * T_CMB_UK ** 2, te * T_CMB_UK ** 2

v4 = cl(TH, EH)
v3 = (V3["Cl_uK2"], V3["Cl_EE_uK2"], V3["Cl_TE_uK2"])
out = {}
for tag, a, b in zip(("TT", "EE", "TE"), v4, v3):
    m = np.abs(b) > 1e-6 * np.max(np.abs(b))
    d = np.abs(a[m] - b[m]) / np.abs(b[m])
    out[tag] = dict(max=float(d.max()), lmax=int(ls[m][np.argmax(d)]),
                    at4=float(abs(a[ls == 4][0] - b[ls == 4][0]) /
                              abs(b[ls == 4][0])))
print("V4 vs V3 C_l:", json.dumps(out, indent=1))

json.dump(dict(rows=rows, v4_vs_v3=out),
          open("/tmp/opencode/alg_fresh_71_compare.json", "w"), indent=1)
