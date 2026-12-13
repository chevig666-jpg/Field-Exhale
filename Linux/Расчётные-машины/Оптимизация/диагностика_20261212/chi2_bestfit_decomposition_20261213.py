"""Разложение χ² контрольной лучшей модели по полной 613×613 ковариации.

Проверяет, в какой конвенции посчитан `tool_check_best_fit_chi2 = 584.29`
из `planck_lite_model_chi2_full_20261212.json`: полная квадратичная форма
`d^T C^-1 d` или сумма независимых подматриц каналов.

Считает ту же контрольную теорию (`bf_lite_...minimum.theory_cl`), те же
613 бинов и те же окна, что и драйвер, и три разложения:

1. полная форма `d^T C^-1 d` — то, что делает драйвер;
2. построчное разложение `sum_b d_b^T (C^-1 d)_b` — аддитивное;
3. независимые подматрицы `sum_b d_b^T C_bb^-1 d_b` — не аддитивные.

Пишет JSON с точными числами и невязками.
"""
import importlib.util
import json
import numpy as np

DRIVER = ("/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация/"
          "диагностика_20261212/planck_lite_model_chi2_full_20261212.py")
OUT = ("/root/Field-Exhale/Linux/Данные-КМВ/"
       "chi2_bestfit_decomposition_20261213.json")
DRIVER_TOTAL = 584.288854792142


def load_driver():
    spec = importlib.util.spec_from_file_location("chi2_driver", DRIVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    mod = load_driver()
    x, sig, cov, blmin, blmax, w = mod.load_planck()
    sel = mod.selected_bins(blmin, blmax)
    if len(sel) != 613:
        raise RuntimeError(f"expected 613 bins, got {len(sel)}")

    th = mod.load_theory(mod.BASE +
                         "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    bf = np.array([mod.bin_model(th[tag], tag, j, blmin, blmax, w)
                   for tag, j in sel])
    d = x - bf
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
    for lo, hi in ((30, 500), (501, 800), (801, 1500), (1501, 2508)):
        r = np.array([i for i, (t, j) in enumerate(sel)
                      if lo <= float(np.mean(mod.window_l(
                          t, j, blmin, blmax)[0])) <= hi])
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

    out = {
        "model": "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl",
        "likelihood": "plik_lite_v22_TTTEEE",
        "bins": 613,
        "total_chi2_full_cov": total,
        "total_chi2_full_cov_per_dof": total / len(sel),
        "driver_total": DRIVER_TOTAL,
        "driver_total_per_dof": DRIVER_TOTAL / len(sel),
        "driver_minus_decomposition": DRIVER_TOTAL - total,
        "sum_independent_subcov": sum_independent,
        "sum_independent_subcov_per_dof": sum_independent / len(sel),
        "total_minus_sum_independent": total - sum_independent,
        "total_minus_sum_independent_per_dof": (
            (total - sum_independent) / len(sel)),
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
        "sum_band_independent_subcov": float(
            sum(v["independent_subcov"] for v in bands.values())),
        "sum_band_row_split_full_inverse": float(
            sum(v["row_split_full_inverse"] for v in bands.values())),
        "note": (
            "Драйвер считает контроль лучшей модели по полной 613×613 "
            "ковариации: chi2(x, bf, cov[rows, rows]) при rows = все 613 "
            "бинов. Поэтому 584.29 — уже полная квадратичная форма, та же "
            "конвенция, что и 1240.56. Числа каналов и полос в этом JSON "
            "даны в двух конвенциях: независимые подматрицы (не аддитивны) "
            "и построчное разложение полной формы (аддитивно)."
        ),
    }
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("saved", OUT)


if __name__ == "__main__":
    main()
