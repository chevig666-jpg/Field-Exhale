"""Область действия побитовости: lmax 1500 против 2508, строка 85 и 86.

Проверяет на телефоне (ARM), один и тот же код, physical bg:
  85: idx85_phys_2508 vs chk85_repro (1500) vs recover_1606 (1500)
  86: idx86_phys_2508 vs recover_1606 (1500)
  2266: B2 (x86) vs телефон (ARM) — для контраста, это не побитовость.

Пишет JSON, который цитирует канон 2.2 в §7/§8.
"""
import json
import numpy as np

BASE = "/root/Field-Exhale/Linux/Данные-КМВ/"
OUT = BASE + "bitwise_scope_20261213.json"


def row_diff(a, b, i, n):
    n = min(n, a["TH"].shape[1], b["TH"].shape[1])
    dT = np.abs(a["TH"][i, :n] - b["TH"][i, :n])
    dE = np.abs(a["EH"][i, :n] - b["EH"][i, :n])
    j = int(np.argmax(dT))
    ls = np.arange(2, n + 2)
    hi = ls >= 31
    return {
        "max_abs_dTH": float(dT.max()),
        "max_abs_dTH_l": int(ls[j]),
        "max_abs_dEH": float(dE.max()),
        "max_abs_dTH_l_ge_31": float(dT[hi].max()),
        "max_rel_dTH": float(dT.max() / np.max(np.abs(b["TH"][i]))),
    }


def main():
    r85 = np.load(BASE + "cmb11b_checkpoint_idx85_phys_2508_20261212.npz")
    r86 = np.load(BASE + "cmb11b_checkpoint_idx86_phys_2508_20261212.npz")
    q85 = np.load(BASE + "cmb11b_checkpoint_chk85_repro_20261211.npz")
    rec = np.load(BASE + "cmb11b_checkpoint_recover_1606.npz")
    rec3 = np.load(BASE + "cmb11b_checkpoint_recover_k03_20261211.npz")
    b2 = np.load(BASE + "cmb11b_checkpoint_family_l2508_20261212_b2.npz")
    ph = np.load(BASE + "cmb11b_checkpoint_idx2266_phys_20261212.npz")

    out = {
        "env": "ARM phone, lmax=1500 vs 2508, same code, physical bg",
        "row85": {
            "phys2508_vs_chk85_repro": row_diff(r85, q85, 85, 1499),
            "phys2508_vs_recover_1606": row_diff(r85, rec, 85, 1499),
            "recover_1606_vs_recover_k03": row_diff(rec, rec3, 85, 1499),
        },
        "row86": {
            "phys2508_vs_recover_1606": row_diff(r86, rec, 86, 1499),
            "phys2508_vs_recover_k03": row_diff(r86, rec3, 86, 1499),
            "recover_1606_vs_recover_k03": row_diff(rec, rec3, 86, 1499),
        },
        "row2266_x86_vs_arm": row_diff(b2, ph, 2266, 2507),
        "fills_vs_recover_1606": {},
    }
    for i in (3, 13, 73, 85, 86):
        f = np.load(BASE + f"cmb11b_checkpoint_idx{i}_phys_2508_20261212.npz")
        out["fills_vs_recover_1606"][str(i)] = row_diff(f, rec, i, 1499)
    out["row86"]["phys2508_vs_recover_1606"]["bands"] = {}
    ls = np.arange(2, 1501)
    dT = np.abs(r86["TH"][86, :1499] - rec["TH"][86])
    for lo, hi in ((2, 30), (31, 500), (501, 1000), (1001, 1500)):
        s = (ls >= lo) & (ls <= hi)
        out["row86"]["phys2508_vs_recover_1606"]["bands"][f"{lo}-{hi}"] = float(dT[s].max())

    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("saved", OUT)


if __name__ == "__main__":
    main()
