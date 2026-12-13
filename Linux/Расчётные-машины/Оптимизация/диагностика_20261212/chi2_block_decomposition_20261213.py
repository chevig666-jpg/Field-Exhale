"""Разложение полного 613-бинового χ² по каналам и источник разницы 2,49.

Проверяет гипотезу «разница между полным χ² и суммой каналов — это бины
l = 2–29». В plik_lite таких бинов нет: все окна начинаются с l = 30.

Считает три разложения одной квадратичной формы d^T C^-1 d:

1. независимые подматрицы: sum_b d_b^T C_bb^-1 d_b — то, что печатает
   planck_lite_model_chi2_full_20261212.py; сумма не обязана равняться
   полному χ², потому что игнорирует кросс-канальную ковариацию;
2. построчное разложение полной формы: sum_b d_b^T (C^-1 d)_b = total;
3. блочно-диагональная часть полной C^-1 плюс парные кросс-члены:
   sum_b d_b^T (C^-1)_bb d_b + sum_{b<c} 2 d_b^T (C^-1)_bc d_c = total.

Пишет JSON с точными числами и невязками тождеств.
"""
import json
import numpy as np

BASE = ("/root/Field-Exhale/Linux/Первоисточники/planck/likelihood/"
        "plik_lite/plik_lite_v22_TTTEEE.clik/clik/lkl_0/_external/")
MODEL = ("/root/Field-Exhale/Linux/Данные-КМВ/"
         "cmb11b_cl_family_l2508_20261212.npz")
OUT = ("/root/Field-Exhale/Linux/Данные-КМВ/"
       "chi2_block_decomposition_20261213.json")
N_TT, N_TE, N_EE = 215, 199, 199
STARTS = {"TT": 0, "TE": 2479, "EE": 4958}
IDX0 = {"TT": 0, "TE": 215, "EE": 430}
L0 = 30
LMAX_MODEL = 2508


def load_planck():
    dat = np.loadtxt(BASE + "cl_cmb_plik_v22.dat")
    x, sig = dat[:, 1], dat[:, 2]
    raw = open(BASE + "c_matrix_plik_v22.dat", "rb").read()
    a = np.frombuffer(raw, dtype="<f8", count=613 * 613, offset=4)
    m = a.reshape(613, 613, order="F")
    cov = np.triu(m) + np.triu(m, 1).T
    blmin = np.loadtxt(BASE + "blmin.dat").astype(int)
    blmax = np.loadtxt(BASE + "blmax.dat").astype(int)
    w = np.loadtxt(BASE + "bweight.dat")
    return x, sig, cov, blmin, blmax, w


def model_arrays():
    d = np.load(MODEL)
    ls = d["ls"].astype(int)
    out = {}
    for tag, key in (("TT", "Cl_uK2"), ("TE", "Cl_TE_uK2"),
                     ("EE", "Cl_EE_uK2")):
        arr = np.full(int(ls.max()) + 1, np.nan)
        arr[ls] = d[key]
        out[tag] = arr
    return out


def window_l(tag, j, blmin, blmax):
    i = IDX0[tag] + j
    idx = np.arange(blmin[i], blmax[i] + 1)
    return L0 + (idx - STARTS[tag]), idx


def bin_model(cl, tag, j, blmin, blmax, w):
    l, idx = window_l(tag, j, blmin, blmax)
    return float(np.sum(cl[l] * w[idx]))


def main():
    x, sig, cov, blmin, blmax, w = load_planck()
    cl = model_arrays()
    sel = []
    for tag, n in (("TT", N_TT), ("TE", N_TE), ("EE", N_EE)):
        for j in range(n):
            l, _ = window_l(tag, j, blmin, blmax)
            if l.max() > LMAX_MODEL:
                raise RuntimeError(f"{tag} bin {j} exceeds lmax")
            sel.append((tag, j))
    if len(sel) != 613:
        raise RuntimeError(f"expected 613 bins, got {len(sel)}")
    m = np.array([bin_model(cl[tag], tag, j, blmin, blmax, w)
                  for tag, j in sel])
    d = x - m
    inv = np.linalg.inv(cov)
    sol = inv @ d
    total = float(d @ sol)

    rows = {tag: np.array([i for i, (t, _) in enumerate(sel) if t == tag])
            for tag in ("TT", "TE", "EE")}

    per = {}
    sum_independent = 0.0
    sum_row_split = 0.0
    sum_block_diag = 0.0
    for tag, r in rows.items():
        db = d[r]
        independent = float(db @ np.linalg.solve(cov[np.ix_(r, r)], db))
        row_split = float(db @ sol[r])
        block_diag = float(db @ inv[np.ix_(r, r)] @ db)
        per[tag] = {
            "bins": int(len(r)),
            "independent_subcov": independent,
            "row_split_full_inverse": row_split,
            "block_diag_full_inverse": block_diag,
            "independent_minus_row_split": independent - row_split,
            "row_split_minus_block_diag": row_split - block_diag,
        }
        sum_independent += independent
        sum_row_split += row_split
        sum_block_diag += block_diag

    pair = {}
    for a, b in (("TT", "TE"), ("TT", "EE"), ("TE", "EE")):
        ra, rb = rows[a], rows[b]
        pair[f"{a}-{b}"] = float(
            2.0 * d[ra] @ inv[np.ix_(ra, rb)] @ d[rb])
    sum_pair = float(sum(pair.values()))

    bands = {}
    band_edges = ((30, 500), (501, 800), (801, 1500), (1501, 2508))
    for lo, hi in band_edges:
        r = np.array([i for i, (t, j) in enumerate(sel)
                      if lo <= float(np.mean(window_l(t, j, blmin, blmax)[0]))
                      <= hi])
        if not len(r):
            continue
        dr = d[r]
        independent = float(dr @ np.linalg.solve(cov[np.ix_(r, r)], dr))
        row_split = float(dr @ sol[r])
        bands[f"{lo}-{hi}"] = {
            "bins": int(len(r)),
            "independent_subcov": independent,
            "row_split_full_inverse": row_split,
            "independent_per_bin": independent / len(r),
            "row_split_per_bin": row_split / len(r),
        }
    sum_band_independent = float(
        sum(v["independent_subcov"] for v in bands.values()))
    sum_band_row_split = float(
        sum(v["row_split_full_inverse"] for v in bands.values()))

    ls_all = []
    for tag, j in sel:
        l, _ = window_l(tag, j, blmin, blmax)
        ls_all.extend(l.tolist())

    out = {
        "model": MODEL.split("/")[-1],
        "likelihood": "plik_lite_v22_TTTEEE",
        "bins": 613,
        "l_min": int(min(ls_all)),
        "l_max": int(max(ls_all)),
        "bins_below_30": int(sum(1 for l in ls_all if l < 30)),
        "total_chi2": total,
        "sum_independent_subcov": sum_independent,
        "total_minus_sum_independent": total - sum_independent,
        "sum_row_split_full_inverse": sum_row_split,
        "row_split_minus_total": sum_row_split - total,
        "sum_block_diag_full_inverse": sum_block_diag,
        "sum_block_diag_minus_independent": sum_block_diag - sum_independent,
        "pair_cross_terms": pair,
        "sum_pair_cross_terms": sum_pair,
        "block_diag_plus_pair_minus_total": (
            sum_block_diag + sum_pair - total),
        "per_block": per,
        "bands": bands,
        "sum_band_independent_subcov": sum_band_independent,
        "sum_band_row_split_full_inverse": sum_band_row_split,
        "band_row_split_minus_total": sum_band_row_split - total,
        "note": (
            "Все 613 бинов plik_lite имеют l >= 30 по построению; бинов "
            "l = 2–29 в векторе нет. Разница между полным χ² и суммой "
            "независимых подматриц — кросс-канальная ковариация TT/TE/EE, "
            "а не низкие l. Построчное разложение полной формы и "
            "блочно-диагональное разложение дают total с невязкой ~1e-12."
        ),
    }
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("saved", OUT)


if __name__ == "__main__":
    main()
