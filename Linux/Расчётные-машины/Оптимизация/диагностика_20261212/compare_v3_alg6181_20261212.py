"""Impact of replacing rows 61/81 in V3 by the true algebraic solution."""
import json
import numpy as np

BASE = "/root/Field-Exhale/Linux/Данные-КМВ/"
V3 = np.load(BASE + "cmb11b_cl_project71_v3_20261212.npz")
A_S, NS, K0, T_CMB_UK = 2.1e-9, 0.965, 0.05, 2.7255e6
LMAX = 1500
ks = V3["ks"]
TH = V3["TH"].copy()
EH = V3["EH"].copy()
for idx in (61, 81):
    d = np.load(f"/tmp/opencode/alg_fresh/alg_{idx:03d}.npz")
    TH[idx] = d["TH"]
    EH[idx] = d["EH"]

ls = np.arange(2, LMAX + 1)
base = (ks / K0)[:, None] ** (NS - 1.0)
pref = (16.0 * np.pi / 9.0) * A_S
ctnorm = (ls - 1.0) * ls * (ls + 1.0) * (ls + 2.0)
Efull = EH * np.sqrt(ctnorm)[None, :]

def cl(th, eh):
    tt = pref * np.trapezoid(th ** 2 * base, x=np.log(ks), axis=0)
    ee = pref * np.trapezoid((eh * np.sqrt(ctnorm)[None, :]) ** 2 * base,
                             x=np.log(ks), axis=0)
    te = pref * np.trapezoid(th * eh * np.sqrt(ctnorm)[None, :] * base,
                             x=np.log(ks), axis=0)
    return tt * T_CMB_UK ** 2, ee * T_CMB_UK ** 2, te * T_CMB_UK ** 2

new = cl(TH, EH)
old = (V3["Cl_uK2"], V3["Cl_EE_uK2"], V3["Cl_TE_uK2"])
out = {}
for tag, a, b in zip(("TT", "EE", "TE"), new, old):
    m = np.abs(b) > 1e-6 * np.max(np.abs(b))
    d = np.abs(a[m] - b[m]) / np.abs(b[m])
    out[tag] = dict(max=float(d.max()), lmax=int(ls[m][np.argmax(d)]),
                    at4=float(abs(a[ls == 4][0] - b[ls == 4][0]) /
                              abs(b[ls == 4][0])))
print(json.dumps(out, indent=1))
