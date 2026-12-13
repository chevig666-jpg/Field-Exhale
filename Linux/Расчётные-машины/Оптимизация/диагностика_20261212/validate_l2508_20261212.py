"""Проверки расширения до l=2508: контроль против CAMB, семья против V3 и старого продукта.

1. Контроль δc=0 (`stage1_l2508`) на том же коде и той же k-сетке
   сравнивается с CAMB (unlensed) по полосам l: 30–1500, 1501–2000,
   2001–2508. Это проверка кода на высоких l, не вердикт.
2. Семья `family_l2508` сравнивается с двумя продуктами:
   - V3 — только при l≥30; V3 заполняет 87–89, поэтому его низкие l
     отличаются по построению и эталоном там не являются;
   - старый `recover_k03` (тоже исключает 87–89) — весь диапазон 2–1500.
"""
import json
import numpy as np

BASE = ("/root/Field-Exhale/Linux/Данные-КМВ/")
CTRL = BASE + "cmb11b_cl_stage1_l2508_20261212.npz"
FAM = BASE + "cmb11b_cl_family_l2508_20261212.npz"
V3 = BASE + "cmb11b_cl_project71_v3_20261212.npz"
OLD = BASE + "cmb11b_cl_recover_k03_20261211.npz"
OUT = BASE + "validate_l2508_20261212.json"


def bands():
    return [(30, 500), (501, 800), (801, 1200), (1201, 1500),
            (1501, 1800), (1801, 2000), (2001, 2508),
            (30, 1500), (1501, 2508)]


def main():
    out = {"control_vs_camb": {}, "family_vs_v3": {},
           "family_vs_old": {},
           "notes": {
               "family_vs_v3": ("V3 заполняет 87–89, поэтому при l<30 он "
                                "не эталон; сравнение с V3 действительно "
                                "при l>=30."),
               "family_vs_old": ("recover_k03 исключает 87–89, как и "
                                 "семья; это низкочастотный эталон."),
           }}

    c = np.load(CTRL)
    ls = c["ls"].astype(int)
    for tag, own, ref in (("TT", "Cl_uK2", "Cl_camb_uK2"),
                          ("EE", "Cl_EE_uK2", "Cl_camb_EE_uK2"),
                          ("TE", "Cl_TE_uK2", "Cl_camb_TE_uK2")):
        a, b = c[own], c[ref]
        rows = {}
        for lo, hi in bands():
            sel = (ls >= lo) & (ls <= hi)
            if not np.any(sel):
                continue
            if tag == "TE":
                rows[f"{lo}-{hi}"] = {
                    "l": [int(ls[sel].min()), int(ls[sel].max())],
                    "n": int(sel.sum()),
                    "corr": float(np.corrcoef(a[sel], b[sel])[0, 1]),
                    "max_abs_diff_over_max_ref": float(
                        np.max(np.abs(a[sel] - b[sel]))
                        / np.max(np.abs(b[sel]))),
                }
            else:
                r = a[sel] / b[sel]
                rows[f"{lo}-{hi}"] = {
                    "l": [int(ls[sel].min()), int(ls[sel].max())],
                    "n": int(sel.sum()),
                    "max_abs_rel": float(np.max(np.abs(r - 1))),
                    "median_rel": float(np.median(r) - 1),
                }
        out["control_vs_camb"][tag] = rows

    f = np.load(FAM)
    lf = f["ls"].astype(int)
    v = np.load(V3)
    lv = v["ls"].astype(int)
    common = np.intersect1d(lf, lv)
    if common.min() != 2 or common.max() < 1500:
        raise RuntimeError("family and V3 l grids do not overlap 2..1500")
    idxf = np.searchsorted(lf, common)
    idxv = np.searchsorted(lv, common)
    for tag, key in (("TT", "Cl_uK2"), ("EE", "Cl_EE_uK2"),
                     ("TE", "Cl_TE_uK2")):
        a, b = f[key][idxf], v[key][idxv]
        rows = {}
        for lo, hi in [(2, 10), (11, 29), (30, 800), (801, 1500),
                       (30, 1500)]:
            sel = (common >= lo) & (common <= hi)
            if not np.any(sel):
                continue
            r = a[sel] / b[sel]
            rows[f"{lo}-{hi}"] = {
                "n": int(sel.sum()),
                "max_abs_rel": float(np.max(np.abs(r - 1))),
                "median_rel": float(np.median(r) - 1),
            }
        out["family_vs_v3"][tag] = rows

    o = np.load(OLD)
    lo_ls = o["ls"].astype(int)
    common_o = np.intersect1d(lf, lo_ls)
    if common_o.min() != 2 or common_o.max() < 1500:
        raise RuntimeError("family and old l grids do not overlap 2..1500")
    idxf_o = np.searchsorted(lf, common_o)
    idxo = np.searchsorted(lo_ls, common_o)
    for tag, key in (("TT", "Cl_uK2"), ("EE", "Cl_EE_uK2"),
                     ("TE", "Cl_TE_uK2")):
        a, b = f[key][idxf_o], o[key][idxo]
        rows = {}
        for lo, hi in [(2, 10), (11, 29), (30, 800), (801, 1500),
                       (30, 1500)]:
            sel = (common_o >= lo) & (common_o <= hi)
            if not np.any(sel):
                continue
            r = a[sel] / b[sel]
            rows[f"{lo}-{hi}"] = {
                "n": int(sel.sum()),
                "max_abs_rel": float(np.max(np.abs(r - 1))),
                "median_rel": float(np.median(r) - 1),
            }
        out["family_vs_old"][tag] = rows

    print(json.dumps(out, indent=1, ensure_ascii=False))
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("saved", OUT)


if __name__ == "__main__":
    main()
