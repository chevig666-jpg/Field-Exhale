#!/usr/bin/env python3
"""Вердикт по линзированному спектру и χ² — проход 17.12.2026 после амендаций.

Считает по прежней пререгистрации 2.15 (§3, §5), заморозке эталонов
16.12.2026 и двум датированным амендациям 17.12.2026:
  * `амендация_P1_эталон_и_dc0_контроль_20261217.md` — P1 проверяется на
    dc=0-контроле против same-physics CAMB-эталона; для dc=0.06 CAMB-
    сравнение не применимо;
  * `амендация_AB_прямая_валидация_20261217.md` — A/B = прямая валидация
    оператора на двух CAMB-входах + совпадение χ²-статусов A и B (и
    триггера EE-правила); прежняя мультипликативная метрика A/B остаётся
    диагностикой.

Пороги χ², домены, бины, полосы и определения P2/P3 не меняются.
Старые скрипт/JSON/лог 16.12.2026 не перезаписываются.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OPT = HERE.parent
LINUX = OPT.parents[1]
REPO = LINUX.parent
DATA = LINUX / "Данные-КМВ"
REPORTS = LINUX / "Отчёты-расчётов"
for p in (str(HERE), str(OPT)):
    if p not in sys.path:
        sys.path.insert(0, p)

import planck_lite_model_chi2_full_20261212 as PL  # noqa: E402
import compare_family_control as CFC  # noqa: E402

PREREG = REPORTS / "prereg_lensed_chi2_20261215.md"
ADDENDUM = REPORTS / "уточнение_chi2_и_метрик_20261216.md"
TRACING = REPORTS / "заморозка_эталонов_P1_P2_и_трактовка_20261216.md"
AMEND_P1 = REPORTS / "амендация_P1_эталон_и_dc0_контроль_20261217.md"
AMEND_AB = REPORTS / "амендация_AB_прямая_валидация_20261217.md"
DEFAULT_PRODUCT = DATA / "cmb11b_cl_family_l2708_20261216_r2.npz"
P1_DC0_REF = DATA / "camb_linear_ref_dc000_l2508_20261217.npz"
P1_DC0_JSONCHECK = REPORTS / "dc0_check_product_20261217.json"
P1_DC0_PRODUCT = DATA / "cmb11b_cl_dc000_l2708_20261217.npz"
DIAG_SUMMARY = HERE / "p1_разбор_20261217" / "diag_summary.json"
P2_REF = DATA / "camb_gr_lin_lensed_control_20261216.npz"
GR_NL = DATA / "camb_gr_nl_control_20261216.npz"
GR_LIN = DATA / "camb_gr_lin_control_20261216.npz"
CONTROL_JSON = DATA / "chi2_gr_nl_control_20261216.json"
P2_JSON = DATA / "camb_gr_lin_lensed_control_20261216.json"

# Замороженные sha256 входов и доказательств (17.12.2026).
EXPECTED_PRODUCT_SHA = "1a29aab686e9ea13d18b8b16a3dfaac9e5ed2fa6bd209d9a023f85fcec722407"
EXPECTED_P2_REF_SHA = "bb97b42cd565898894ca0a28fb37b4fff022dfbbe094fa70230042ec6925daa9"
EXPECTED_GR_NL_SHA = "51b5ff6075e7ea0a86a980c989211ddc2b2faf0187f9d8b85441672b0d0d72a5"
EXPECTED_GR_LIN_SHA = "dbbf262ac7320d126ca7b485dae8b99293111ac92aef6e6d398ccff1b659d830"
EXPECTED_P1_DC0_REF_SHA = "5212611687d23a2ad697a9cef5a48bb16765b7d1a946196b4f01e438d9607450"
EXPECTED_DIAG_SUMMARY_SHA = "5d9333385e8b5dfa6550ac32a7d746aa9c36408afce825bd0e72887f2e34ba75"

LMAX = 2508
DOMAIN_THRESHOLDS = {
    "full_613": {"bins": 613, "pass": 88, "tension": 175},
    "linear_lmax_le_1000": {"bins": 342, "pass": 65, "tension": 131},
    "nonlinear_lmax_gt_1000": {"bins": 271, "pass": 58, "tension": 116},
    "lmax_le_1500": {"bins": 507, "pass": None, "tension": None},
}
CHI2_BANDS = ((30, 500), (501, 800), (801, 1500), (1501, 2508))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO.resolve()))
    except ValueError:
        return str(path.resolve())


def file_info(path: Path) -> dict:
    return {
        "path": rel(path),
        "size": int(path.stat().st_size),
        "sha256": sha256_file(path),
        "md5": md5_file(path),
    }


def sign_changes(values) -> int:
    prev = 0
    n = 0
    for x in np.asarray(values, dtype=float):
        if x == 0.0 or not np.isfinite(x):
            continue
        s = 1 if x > 0.0 else -1
        if prev and s != prev:
            n += 1
        prev = s
    return n


def load_json(path: Path) -> dict:
    return json.loads(path.read_text())


def product_full(d: dict, key: str, ls_key: str) -> tuple[np.ndarray, np.ndarray]:
    if key not in d:
        raise RuntimeError(f"в продукте нет поля {key}")
    ls = np.asarray(d[ls_key], dtype=int)
    arr = np.asarray(d[key], dtype=float)
    if len(arr) != len(ls):
        raise RuntimeError(f"{key}: длина {len(arr)} != {ls_key} {len(ls)}")
    out = np.full(int(ls.max()) + 1, np.nan, dtype=float)
    out[ls] = arr
    return out, ls


def control_full(path: Path, keys: dict[str, str]) -> tuple[dict[str, np.ndarray], np.ndarray]:
    with np.load(path, allow_pickle=True) as d:
        ls = np.asarray(d["ls"], dtype=int)
        out = {}
        for tag, key in keys.items():
            arr = np.asarray(d[key], dtype=float)
            if len(arr) != len(ls):
                raise RuntimeError(f"{path.name}:{key}: длина {len(arr)} != {len(ls)}")
            full = np.full(int(ls.max()) + 1, np.nan, dtype=float)
            full[ls] = arr
            out[tag] = full
    return out, ls


def check_hash_against_json(npz_path: Path, json_path: Path, key_path: tuple[str, ...]) -> dict:
    info = {"npz": file_info(npz_path), "json": None, "expected_sha256": None, "ok": None}
    if not json_path.exists():
        info["note"] = "JSON не найден; сверить хеш не с чем"
        return info
    meta = load_json(json_path)
    node = meta
    for k in key_path:
        node = node[k]
    expected = node.get("sha256") if isinstance(node, dict) else None
    info["json"] = file_info(json_path)
    info["expected_sha256"] = expected
    if expected is not None:
        info["ok"] = bool(expected == info["npz"]["sha256"])
    return info


# ---------------------------------------------------------------------------
# P1
# ---------------------------------------------------------------------------

def bands_p1():
    out = [(2, 50, False, 0.005, "D1")]
    for lo in range(50, 1950, 50):
        out.append((lo, lo + 50, False, 0.005, "D1"))
    out.append((1950, 2000, True, 0.005, "D1"))
    out.append((2001, 2050, False, 0.010, "D2"))
    for lo in range(2050, 2450, 50):
        out.append((lo, lo + 50, False, 0.010, "D2"))
    out.append((2450, 2500, True, 0.010, "D2"))
    return out


def calc_p1_amended(p1_dc0_check_path: Path, dc0_product_path: Path,
                    dc0_ref_path: Path) -> dict:
    """P1 по амендации 17.12.2026: вердикт только по dc=0-контролю."""
    if not p1_dc0_check_path.exists():
        raise RuntimeError(f"нет JSON проверки dc=0: {p1_dc0_check_path}")
    if not dc0_product_path.exists():
        raise RuntimeError(f"нет продукта dc=0: {dc0_product_path}")
    if not dc0_ref_path.exists():
        raise RuntimeError(f"нет эталона dc=0: {dc0_ref_path}")
    chk_info = file_info(p1_dc0_check_path)
    chk = load_json(p1_dc0_check_path)
    problems = chk.get("problems")
    if problems is None:
        raise RuntimeError("в JSON проверки dc=0 нет поля problems")
    if problems:
        raise RuntimeError(f"проверка dc=0 сообщила problems={problems[:5]}")
    if chk.get("ref", {}).get("sha256") != EXPECTED_P1_DC0_REF_SHA:
        raise RuntimeError("эталон в JSON проверки dc=0 не совпадает с замороженным")
    ref_info = file_info(dc0_ref_path)
    if ref_info["sha256"] != EXPECTED_P1_DC0_REF_SHA:
        raise RuntimeError("файл эталона dc=0 не совпадает с замороженным sha256")
    prod_info = file_info(dc0_product_path)
    if chk.get("product", {}).get("sha256") != prod_info["sha256"]:
        raise RuntimeError("sha256 продукта dc=0 не совпадает с JSON проверки")
    p1_full = chk.get("p1_full")
    if not isinstance(p1_full, dict):
        raise RuntimeError("в JSON проверки dc=0 нет p1_full")
    # Явная независимая проверка порогов по метрикам (не только numeric_pass).
    limits = (
        ("domain1_band_max_pct", 0.5),
        ("domain2_band_max_pct", 1.0),
        ("point_max_low_pct", 1.0),
        ("point_max_high_pct", 1.5),
    )
    metrics_ok = True
    for key, thr in limits:
        if key not in p1_full or float(p1_full[key]) > thr:
            metrics_ok = False
    if not bool(p1_full.get("R2500_ok")):
        metrics_ok = False
    numeric_pass = bool(p1_full.get("numeric_pass")) and metrics_ok
    return {
        "amendment": rel(AMEND_P1),
        "amendment_sha256": sha256_file(AMEND_P1) if AMEND_P1.exists() else None,
        "status": "PASS" if numeric_pass else "FAIL",
        "numeric_pass": numeric_pass,
        "p1_dc0": {
            "check_json": chk_info,
            "product": prod_info,
            "ref": ref_info,
            "block_done": chk.get("block_done"),
            "block_nfev": chk.get("block_nfev"),
            "formula_rel_diff": chk.get("formula_rel_diff"),
            "p1_full": p1_full,
            "p1_excl_87_88_89": chk.get("p1_excl_87_88_89"),
        },
        "p1_family": {
            "applicable": False,
            "status": "NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF",
            "reason": ("для dc=0.06 нет допустимого CAMB-эталона «той же "
                       "физики»: CAMB с табличной w(a) при cs2=0/1 не "
                       "воспроизводит PH модели; см. P1-амендацию 17.12.2026"),
            "old_frozen_ref": {
                "file": "Linux/Данные-КМВ/camb_linear_ref_family_l2508_20261216.npz",
                "sha256": "4f2a60284e780d9875bcddd746d398bca7f624ece4462635fee3533cda9b8264",
                "defect": "ΛCDM w=-1 без табличной w(a), omch2=Oc*h^2*(1+eps)",
                "first_pass_numeric_pass": False,
                "historical": True,
            },
        },
    }


# ---------------------------------------------------------------------------
# P2 / P3
# ---------------------------------------------------------------------------

def p2_bands_d1():
    out = [(30, 50, False)]
    for lo in range(50, 1000, 50):
        out.append((lo, lo + 50, False))
    return out


def p2_bands_d2():
    out = []
    for lo in range(1000, 2500, 50):
        out.append((lo, lo + 50, lo + 50 == 2500))
    return out


def band_fn_stats(ls, vals, bands):
    out = []
    for lo, hi, inc in bands:
        m = (ls >= lo) & (ls <= hi if inc else ls < hi)
        v = np.asarray(vals, dtype=float)[m]
        if v.size == 0:
            raise RuntimeError(f"P2: пустая полоса [{lo},{hi})")
        out.append({
            "lo": int(lo), "hi": int(hi), "inclusive_hi": bool(inc),
            "n": int(v.size), "mean": float(np.mean(v)),
            "mean_pct": 100.0 * float(np.mean(v)),
            "abs_mean_pct": 100.0 * abs(float(np.mean(v))),
            "max_abs_pct": 100.0 * float(np.max(np.abs(v))),
        })
    return out


def p2_detrend_domain(ls, B, Rs, mask, bands):
    lv = ls[mask]
    bv = np.asarray(B, dtype=float)[mask]
    rv = np.asarray(Rs, dtype=float)[mask]
    if np.any(bv <= 0.0) or np.any(rv <= 0.0):
        raise RuntimeError("P2: non-positive TT/EE in domain")
    x = np.log(lv)
    y = np.log(bv / rv)
    coef = np.polyfit(x, y, 4)
    r = np.exp(y - np.polyval(coef, x)) - 1.0
    pt_i = int(np.argmax(np.abs(r)))
    bands_out = band_fn_stats(lv, r, bands)
    raw = bv / rv - 1.0
    raw_bands = band_fn_stats(lv, raw, bands)
    return {
        "n_points": int(lv.size),
        "poly_deg": 4,
        "poly_coef": [float(c) for c in coef],
        "pt_max_pct": 100.0 * float(np.abs(r).max()),
        "pt_max_l": int(lv[pt_i]),
        "band_max_abs_pct": max(b["abs_mean_pct"] for b in bands_out),
        "band_mean_abs_pct": float(np.mean([b["abs_mean_pct"] for b in bands_out])),
        "band_max_signed_pct": max(b["mean_pct"] for b in bands_out),
        "band_min_signed_pct": min(b["mean_pct"] for b in bands_out),
        "bands": bands_out,
        "sign_changes_detrended_above_1e-6": int(
            sign_changes(r[np.abs(r) > 1e-6])),
        "raw_without_detrend": {
            "pt_max_abs_pct": 100.0 * float(np.abs(raw).max()),
            "band_max_abs_pct": max(b["abs_mean_pct"] for b in raw_bands),
            "band_max_signed_pct": max(b["mean_pct"] for b in raw_bands),
            "band_min_signed_pct": min(b["mean_pct"] for b in raw_bands),
            "bands": raw_bands,
            "sign_changes_above_1e-6": int(
                sign_changes(raw[np.abs(raw) > 1e-6])),
        },
    }


def zero_crossings(ls, y, lo, hi):
    ls = np.asarray(ls, dtype=float)
    y = np.asarray(y, dtype=float)
    out = []
    for i in range(len(ls) - 1):
        y0, y1 = y[i], y[i + 1]
        if y0 == 0.0:
            z = ls[i]
            if lo < z < hi:
                out.append(float(z))
            continue
        if y0 * y1 < 0.0:
            z = ls[i] - y0 * (ls[i + 1] - ls[i]) / (y1 - y0)
            if lo < z < hi:
                out.append(float(z))
    return out


def te_amp_domain(ls, B, Rs, mask):
    lv = ls[mask]
    b = np.asarray(B, dtype=float)[mask]
    r = np.asarray(Rs, dtype=float)[mask]
    u = np.log(lv)
    ln_mean = float(np.mean(u))
    half = 0.5 * float(np.max(u) - np.min(u))
    if half == 0.0:
        raise RuntimeError("TE amplitude: вырожденный домен")
    t = (u - ln_mean) / half
    V = np.polynomial.legendre.legvander(t, 4)
    X = V * r[:, None]
    coef, *_ = np.linalg.lstsq(X, b, rcond=None)
    q = V @ coef
    qR = q * r
    delta = b - qR
    den = float(np.max(np.abs(r)))
    return {
        "n_points": int(lv.size),
        "ln_mean": ln_mean,
        "ln_half_range": half,
        "legendre_deg": 4,
        "coef": [float(c) for c in coef],
        "q_min": float(np.min(q)),
        "q_max": float(np.max(q)),
        "max_abs_delta": float(np.max(np.abs(delta))),
        "max_abs_R_shift": den,
        "metric_max_abs_delta_over_max_abs_C": float(np.max(np.abs(delta)) / den),
        "metric_pct": 100.0 * float(np.max(np.abs(delta)) / den),
        "threshold_pct": 1.0,
        "pass": bool(float(np.max(np.abs(delta)) / den) <= 0.01),
        "without_smooth_amplitude_pct": 100.0 * float(np.max(np.abs(b - r)) / den),
        "local_zero_l": [float(x) for x in lv[np.abs(delta) > 0.99 * np.abs(delta).max()][:5]],
    }


def calc_p2_p3(product: dict, p2_ref_path: Path) -> tuple[dict, dict]:
    keys_ref = {
        "TT": "Cl_GR_lin_lens_TT_uK2",
        "EE": "Cl_GR_lin_lens_EE_uK2",
        "TE": "Cl_GR_lin_lens_TE_uK2",
    }
    R_full, _ = control_full(p2_ref_path, keys_ref)
    B_full = {}
    for tag in ("TT", "EE", "TE"):
        arr, ls_lens = product_full(product, f"Cl_{tag}_lens_uK2", "ls_lensed")
        B_full[tag] = arr
    if int(ls_lens.min()) > 2 or int(ls_lens.max()) < 2508:
        raise RuntimeError(f"P2: ls_lensed={ls_lens.min()}..{ls_lens.max()}")
    ls = np.arange(2, 2509, dtype=float)
    B = {t: B_full[t][ls.astype(int)] for t in ("TT", "EE", "TE")}
    R = {t: R_full[t][ls.astype(int)] for t in ("TT", "EE", "TE")}
    for tag in ("TT", "EE", "TE"):
        if not (np.all(np.isfinite(B[tag])) and np.all(np.isfinite(R[tag]))):
            raise RuntimeError(f"P2: non-finite {tag}")
    if np.any(B["TT"] <= 0) or np.any(R["TT"] <= 0) or np.any(B["EE"] <= 0) or np.any(R["EE"] <= 0):
        raise RuntimeError("P2: TT/EE non-positive")

    alpha = {}
    alpha_rms = {}
    for tag in ("TT", "EE"):
        a, rms = CFC.alpha_from_residual(ls, B[tag], R[tag], 150.0, 1000.0, 4)
        alpha[tag] = float(a)
        alpha_rms[tag] = float(rms)

    R_shift = {
        "TT": CFC.resample(ls, R["TT"], alpha["TT"]),
        "EE": CFC.resample(ls, R["EE"], alpha["EE"]),
        "TE": CFC.resample_signed(ls, R["TE"], alpha["TT"]),
    }
    masks = {
        "D1": (ls >= 30) & (ls <= 1000),
        "D2": (ls >= 1000) & (ls <= 2500),
    }
    bands = {"D1": p2_bands_d1(), "D2": p2_bands_d2()}

    TT = {}
    for dom in ("D1", "D2"):
        TT[dom] = p2_detrend_domain(ls, B["TT"], R_shift["TT"],
                                    masks[dom], bands[dom])
    TT_pass = bool(
        TT["D1"]["band_max_abs_pct"] <= 0.2
        and TT["D1"]["pt_max_pct"] <= 1.0
        and TT["D2"]["band_max_abs_pct"] <= 1.0
        and TT["D2"]["pt_max_pct"] <= 2.0
    )

    EE = {}
    for dom in ("D1", "D2"):
        EE[dom] = p2_detrend_domain(ls, B["EE"], R_shift["EE"],
                                    masks[dom], bands[dom])
    ee_domain_mask = (ls >= 30) & (ls <= 2500)
    max_abs_B_ee = float(np.max(np.abs(B["EE"][ee_domain_mask])))
    ee_above = np.abs(B["EE"]) > 1e-6 * max_abs_B_ee
    ee_region = ee_domain_mask & ee_above
    ee_neg = int(np.sum(B["EE"][ee_region] <= 0.0))
    ee_sign_ok = bool(ee_neg == 0)
    ee_alpha_ok = bool(0.0064 <= alpha["EE"] <= 0.0084)
    ee_special_pass = bool(
        ee_alpha_ok
        and EE["D1"]["band_max_abs_pct"] <= 1.0
        and EE["D2"]["band_max_abs_pct"] <= 1.0
        and ee_sign_ok
    )
    ee_tt_diag_pass = bool(
        EE["D1"]["band_max_abs_pct"] <= 0.2 and EE["D1"]["pt_max_pct"] <= 1.0
        and EE["D2"]["band_max_abs_pct"] <= 1.0 and EE["D2"]["pt_max_pct"] <= 2.0
    )
    EE_out = {
        "D1": EE["D1"], "D2": EE["D2"],
        "alpha_pct": 100.0 * alpha["EE"],
        "alpha_range_pct": [0.64, 0.84],
        "alpha_pass": ee_alpha_ok,
        "band_max_D1_pct": EE["D1"]["band_max_abs_pct"],
        "band_max_D2_pct": EE["D2"]["band_max_abs_pct"],
        "band_threshold_pct": 1.0,
        "sign": {
            "max_abs_B_ee_30_2500": max_abs_B_ee,
            "threshold_abs": 1e-6 * max_abs_B_ee,
            "n_points_above_threshold": int(np.sum(ee_region)),
            "n_nonpositive_above_threshold": ee_neg,
            "min_B_above_threshold": float(np.min(B["EE"][ee_region])),
            "pass": ee_sign_ok,
        },
        "special_pass": ee_special_pass,
        "tt_metric_diagnostic_pass": ee_tt_diag_pass,
    }

    TE = {}
    zB = zero_crossings(ls, B["TE"], 30.0, 2400.0)
    zR = zero_crossings(ls, R["TE"], 30.0, 2400.0)
    zeros_count_ok = bool(len(zB) == len(zR))
    zero_rows = []
    max_zero_diff = None
    if zeros_count_ok:
        for zb, zr in zip(zB, zR):
            sh = 100.0 * (zb / zr - 1.0)
            row = {"z_B": zb, "z_R": zr, "shift_pct": sh}
            if zr <= 100.0:
                row["first_zero_note"] = "первый нуль, отдельно, без порога"
            else:
                diff = abs(sh - 100.0 * alpha["TT"])
                row["abs_diff_vs_alpha_TT_pct"] = diff
                row["consistent"] = bool(diff <= 0.10)
                zero_rows.append(row)
            TE.setdefault("zeros", []).append(row)
        consistent = [r["consistent"] for r in zero_rows]
        te_zero_shifts_ok = bool(all(consistent)) if consistent else False
        max_zero_diff = max((r["abs_diff_vs_alpha_TT_pct"] for r in zero_rows),
                            default=None)
    else:
        te_zero_shifts_ok = False
    te_domain = (ls >= 30) & (ls <= 2500)
    max_abs_R_shift_te = float(np.max(np.abs(R_shift["TE"][te_domain])))
    te_sign_region = te_domain & (np.abs(R_shift["TE"]) > 1e-6 * max_abs_R_shift_te)
    mism = int(np.sum(np.sign(B["TE"][te_sign_region])
                      != np.sign(R_shift["TE"][te_sign_region])))
    te_sign_ok = bool(mism == 0)
    for dom in ("D1", "D2"):
        TE[dom] = te_amp_domain(ls, B["TE"], R_shift["TE"], masks[dom])
    te_amp_pass = bool(TE["D1"]["pass"] and TE["D2"]["pass"])
    te_pass = bool(zeros_count_ok and te_zero_shifts_ok and te_sign_ok and te_amp_pass)
    TE_out = {
        "alpha_shift_source": "alpha_lensed(TT)",
        "alpha_TT_pct": 100.0 * alpha["TT"],
        "zeros_30_2400": {
            "n_B": len(zB), "n_R": len(zR), "counts_equal": zeros_count_ok,
            "pairs": TE.get("zeros", []),
            "max_abs_diff_vs_alpha_TT_pct": max_zero_diff,
            "threshold_pct_points": 0.10,
            "shifts_pass": te_zero_shifts_ok,
        },
        "sign": {
            "max_abs_R_shift_30_2500": max_abs_R_shift_te,
            "threshold_abs": 1e-6 * max_abs_R_shift_te,
            "n_points_checked": int(np.sum(te_sign_region)),
            "n_mismatches": mism,
            "pass": te_sign_ok,
        },
        "amplitude": {
            "D1": TE["D1"], "D2": TE["D2"],
            "threshold_pct": 1.0,
            "pass": te_amp_pass,
        },
        "pass": te_pass,
    }

    p2 = {
        "range": [30, 2500],
        "alpha_lensed_pct": {t: 100.0 * alpha[t] for t in ("TT", "EE")},
        "alpha_residual_rms": alpha_rms,
        "TT": {
            "D1": TT["D1"], "D2": TT["D2"],
            "criteria": {
                "D1": {"band_max_pct": 0.2, "pt_max_pct": 1.0},
                "D2": {"band_max_pct": 1.0, "pt_max_pct": 2.0},
            },
            "pass": TT_pass,
        },
        "EE": EE_out,
        "TE": TE_out,
        "raw_quality": {
            "note": ("качественный пункт §2 P2: те же знак и форма, пики "
                     "вверх +0,74%, плавный амплитудный остаток; пороговые "
                     "числа к сырому отношению не применяются"),
            "TT_raw_D1": TT["D1"]["raw_without_detrend"],
            "TT_raw_D2": TT["D2"]["raw_without_detrend"],
            "EE_raw_D1": EE["D1"]["raw_without_detrend"],
            "EE_raw_D2": EE["D2"]["raw_without_detrend"],
        },
        "numeric_pass": bool(TT_pass and ee_special_pass and te_pass),
        "TT_pass": TT_pass,
        "EE_special_pass": ee_special_pass,
        "TE_pass": te_pass,
    }

    local = {}
    for tag in ("TT", "EE"):
        local[tag] = []
        for lo, hi in ((380.0, 650.0), (700.0, 1000.0)):
            a2, rms2 = CFC.alpha_from_residual(ls, B[tag], R[tag], lo, hi, 2)
            local[tag].append({
                "window": [lo, hi], "poly_deg": 2,
                "alpha_pct": 100.0 * a2, "residual_rms": rms2,
            })
    p3 = {
        "alpha_lensed_pct": {t: 100.0 * alpha[t] for t in ("TT", "EE")},
        "range_pct": [0.64, 0.84],
        "TT_pass": bool(0.0064 <= alpha["TT"] <= 0.0084),
        "EE_pass": bool(0.0064 <= alpha["EE"] <= 0.0084),
        "local_diagnostic": local,
        "pass": bool(0.0064 <= alpha["TT"] <= 0.0084
                     and 0.0064 <= alpha["EE"] <= 0.0084),
    }
    return p2, p3


# ---------------------------------------------------------------------------
# A/B consistency
# ---------------------------------------------------------------------------

def ab_bands():
    out = [(30, 50, False)]
    for lo in range(50, 1000, 50):
        out.append((lo, lo + 50, lo + 50 == 1000))
    return out


def calc_ab(product: dict, gr_nl_path: Path, gr_lin_path: Path) -> tuple[dict, dict]:
    keys_nl = {"TT": "Cl_GR_NL_TT_uK2", "EE": "Cl_GR_NL_EE_uK2",
               "TE": "Cl_GR_NL_TE_uK2"}
    keys_lin = {"TT": "Cl_GR_lin_TT_uK2", "EE": "Cl_GR_lin_EE_uK2",
                "TE": "Cl_GR_lin_TE_uK2"}
    gnl_full, _ = control_full(gr_nl_path, keys_nl)
    glin_full, _ = control_full(gr_lin_path, keys_lin)
    fam_keys = {"TT": "Cl_uK2", "EE": "Cl_EE_uK2", "TE": "Cl_TE_uK2"}
    fam_lin = {}
    for tag, key in fam_keys.items():
        arr, ls_unl = product_full(product, key, "ls")
        fam_lin[tag] = arr
    lensed = {}
    for tag in ("TT", "EE", "TE"):
        arr, ls_lens = product_full(product, f"Cl_{tag}_lens_uK2", "ls_lensed")
        lensed[tag] = arr
    lall = np.arange(0, LMAX + 1)
    A = {}
    B = {}
    for tag in ("TT", "EE", "TE"):
        if len(fam_lin[tag]) <= LMAX or len(gnl_full[tag]) <= LMAX or len(glin_full[tag]) <= LMAX:
            raise RuntimeError(f"A/B: не хватает l до {LMAX} для {tag}")
        if tag in ("TT", "EE"):
            den = glin_full[tag][2:LMAX + 1]
            if np.any(den <= 0.0):
                raise RuntimeError(f"A/B: non-positive GR_lin {tag}")
            a = np.full(LMAX + 1, np.nan)
            a[2:] = gnl_full[tag][2:LMAX + 1] * fam_lin[tag][2:LMAX + 1] / den
        else:
            a = np.full(LMAX + 1, np.nan)
            a[2:] = (gnl_full[tag][2:LMAX + 1]
                     + fam_lin[tag][2:LMAX + 1]
                     - glin_full[tag][2:LMAX + 1])
        b = np.full(LMAX + 1, np.nan)
        b[2:] = lensed[tag][2:LMAX + 1]
        if not (np.all(np.isfinite(a[2:])) and np.all(np.isfinite(b[2:]))):
            raise RuntimeError(f"A/B: non-finite {tag}")
        A[tag] = a
        B[tag] = b

    out = {"range_main": [30, 1000], "bands": [], "TT": {}, "EE": {}, "TE": {}}
    lv = np.arange(30, 1001)
    for tag in ("TT", "EE"):
        rows = []
        for lo, hi, inc in ab_bands():
            m = (lv >= lo) & (lv <= hi if inc else lv < hi)
            sumA = float(np.sum(A[tag][lv[m]]))
            sumB = float(np.sum(B[tag][lv[m]]))
            ratio = abs(sumA - sumB) / sumB
            rows.append({
                "lo": lo, "hi": hi, "inclusive_hi": bool(inc),
                "sum_A": sumA, "sum_B": sumB,
                "rel_abs_pct": 100.0 * ratio,
                "threshold_pct": 0.5,
                "pass": bool(ratio <= 0.005),
            })
        maxr = max(r["rel_abs_pct"] for r in rows)
        pt = np.abs(A[tag][lv] - B[tag][lv]) / B[tag][lv]
        diag2 = np.abs(A[tag][2:1001] - B[tag][2:1001]) / B[tag][2:1001]
        out[tag] = {
            "bands": rows,
            "band_max_rel_abs_pct": maxr,
            "band_all_pass_0.5pct": bool(all(r["pass"] for r in rows)),
            "pt_max_rel_abs_pct_l30_1000": 100.0 * float(pt.max()),
            "pt_max_rel_abs_pct_l2_1000_diag": 100.0 * float(diag2.max()),
        }
    te_abs = np.abs(A["TE"][lv] - B["TE"][lv])
    te_maxB = np.max(np.abs(B["TE"][lv]))
    te_metric = float(np.max(te_abs) / te_maxB)
    te_abs2 = np.abs(A["TE"][2:1001] - B["TE"][2:1001])
    te_maxB2 = np.max(np.abs(B["TE"][2:1001]))
    out["TE"] = {
        "metric_max_abs_delta_over_max_abs_B": te_metric,
        "metric_pct": 100.0 * te_metric,
        "threshold_pct": 0.5,
        "pass": bool(te_metric <= 0.005),
        "diag_l2_1000_pct": 100.0 * float(np.max(te_abs2) / te_maxB2),
    }
    out["ab_ok"] = bool(
        out["TT"]["band_all_pass_0.5pct"]
        and out["EE"]["band_all_pass_0.5pct"]
        and out["TE"]["pass"]
    )
    out["note"] = ("при нарушении A/B вердикт по χ² не выносится "
                   "(пререгистрация 2.15, §2)")
    return out, {"A": A, "B": B}


def calc_ab_amended(product: dict, gr_nl_path: Path, gr_lin_path: Path,
                    diag_summary_path: Path, chi2: dict) -> tuple[dict, dict]:
    """A/B по амендации 17.12.2026: оператор + устойчивость χ² A/B."""
    old_diag, _ = calc_ab(product, gr_nl_path, gr_lin_path)
    if not diag_summary_path.exists():
        raise RuntimeError(f"нет diag_summary.json: {diag_summary_path}")
    got_sha = sha256_file(diag_summary_path)
    if got_sha != EXPECTED_DIAG_SUMMARY_SHA:
        raise RuntimeError(f"diag_summary.json sha256 {got_sha} != {EXPECTED_DIAG_SUMMARY_SHA}")
    diag = load_json(diag_summary_path)
    op_inputs = {}
    operator_ok = True
    for label, key in (("GR_lin", "pipeline_GR"),
                       ("CAMB_family_linear_input", "pipeline_FAM")):
        node = diag[key]
        tt = float(node["TT"]["band_max_pct"])
        ee = float(node["EE"]["band_max_pct"])
        te = float(node["TE"]["metric_pct"])
        ok = bool(tt <= 0.5 and ee <= 0.5 and te <= 0.5)
        op_inputs[label] = {
            "source_key": key,
            "TT_band_max_pct": tt, "EE_band_max_pct": ee,
            "TE_metric_pct": te,
            "threshold_pct": 0.5,
            "pass": ok,
        }
        operator_ok = operator_ok and ok
    statuses_A = {name: chi2["domains"][name]["status"]
                  for name in chi2["domains"]}
    b_dom = chi2["robustness_B"]["domains"]
    statuses_B = {name: b_dom[name]["status"] for name in b_dom}
    eeA = bool(chi2["linear_domain_without_EE"]["EE_rule_trigger"])
    eeB = bool(chi2["robustness_B"]["linear_domain_without_EE"]["EE_rule_trigger"])
    status_match = bool(all(statuses_A[k] == statuses_B[k] for k in statuses_A))
    ee_match = bool(eeA == eeB)
    robustness_ok = bool(status_match and ee_match)
    deltaA = {name: float(chi2["domains"][name]["delta_chi2"]) for name in statuses_A}
    deltaB = {name: float(b_dom[name]["delta_chi2_B"]) for name in b_dom}
    deltaBminusA = {name: float(deltaB[name] - deltaA[name]) for name in statuses_A}
    out = {
        "amendment": rel(AMEND_AB),
        "amendment_sha256": sha256_file(AMEND_AB) if AMEND_AB.exists() else None,
        "operator_direct_validation": {
            "diag_summary": file_info(diag_summary_path),
            "expected_sha256": EXPECTED_DIAG_SUMMARY_SHA,
            "inputs": op_inputs,
            "threshold_pct": 0.5,
            "ok": bool(operator_ok),
        },
        "chi2_robustness_A_vs_B": {
            "statuses_A": statuses_A,
            "statuses_B": statuses_B,
            "statuses_match": status_match,
            "EE_rule_trigger_A": eeA,
            "EE_rule_trigger_B": eeB,
            "EE_rule_trigger_match": ee_match,
            "delta_chi2_A": deltaA,
            "delta_chi2_B": deltaB,
            "delta_chi2_B_minus_A": deltaBminusA,
            "ok": robustness_ok,
            "thresholds_note": ("порогов на Δχ²(B)−Δχ²(A) нет; пороги, "
                                "домены и бины не менялись"),
        },
        "operator_ok": bool(operator_ok),
        "chi2_robustness_ok": bool(robustness_ok),
        "ab_ok": bool(operator_ok and robustness_ok),
        "hybrid_multiplicative_diagnostic": old_diag,
        "note": ("новая процедура A/B от 17.12.2026; старая мультипликативная "
                 "метрика A/B оставлена диагностикой и в вердикт-гейт не входит"),
    }
    return out, {"A": None, "B": None}


# ---------------------------------------------------------------------------
# χ²
# ---------------------------------------------------------------------------

def decide_verdict(lin_status: str, full_status: str, nonlin_status: str,
                   ee_rule_trigger: bool) -> dict:
    """Чистая функция вердикта по §5 пререгистрации 2.15 и правилу EE."""
    linear_effective_status = ("EE_SOURCE_LIMITS" if ee_rule_trigger
                               else lin_status)
    if lin_status == "FAIL":
        if ee_rule_trigger:
            code = "EE_SOURCE_LIMITS"
            core = ("EE_SOURCE_LIMITS: линейный домен ограничивает источник "
                    "EE, не исключение модели")
        else:
            code = "FAIL_LINEAR"
            core = ("FAIL_LINEAR: теория возмущений семьи исключена в "
                    "линейном домене")
    elif full_status == "FAIL":
        if nonlin_status == "FAIL":
            code = "FAIL_NONLINEAR_ONLY"
            core = ("FAIL_NONLINEAR_ONLY: исключён гибрид A (нелинейное "
                    "ядро), линейный домен — " + linear_effective_status)
        else:
            code = "FAIL_FULL_613"
            core = "FAIL_FULL_613: разложение обязательно"
    elif (full_status == "TENSION" or lin_status == "TENSION"
          or nonlin_status == "TENSION"):
        extra = ("; линейный домен — источник EE ограничивает"
                 if ee_rule_trigger and lin_status == "TENSION" else "")
        code = "TENSION"
        core = "TENSION: напряжение, не PASS; разложение записано" + extra
    else:
        code = "PASS"
        core = ("PASS: модель выживает на самом сильном доступном "
                "CMB-тесте; совместимость, не доказательство")
    return {
        "verdict_code": code,
        "verdict_core": core,
        "linear_domain_effective_status": linear_effective_status,
    }


def calc_chi2(product: dict, gr_nl_path: Path, gr_lin_path: Path,
              control_json_path: Path) -> tuple[dict, dict, dict, dict]:
    x, sig, cov, blmin, blmax, w = PL.load_planck()
    sel = PL.selected_bins(blmin, blmax)
    if len(sel) != 613:
        raise RuntimeError(f"χ²: expected 613 bins, found {len(sel)}")
    rows = np.arange(613)
    xx = x[rows]
    ss = sig[rows]
    cv = cov[np.ix_(rows, rows)]
    lmax_bin = np.array([int(PL.window_l(tag, j, blmin, blmax)[0].max())
                         for tag, j in sel])
    lcent_bin = np.array([
        float(np.mean(PL.window_l(tag, j, blmin, blmax)[0]))
        for tag, j in sel
    ])

    control_meta = load_json(control_json_path)
    keys_nl = {"TT": "Cl_GR_NL_TT_uK2", "EE": "Cl_GR_NL_EE_uK2",
               "TE": "Cl_GR_NL_TE_uK2"}
    keys_lin = {"TT": "Cl_GR_lin_TT_uK2", "EE": "Cl_GR_lin_EE_uK2",
                "TE": "Cl_GR_lin_TE_uK2"}
    gnl, _ = control_full(gr_nl_path, keys_nl)
    glin, _ = control_full(gr_lin_path, keys_lin)
    fam_keys = {"TT": "Cl_uK2", "EE": "Cl_EE_uK2", "TE": "Cl_TE_uK2"}
    fam = {}
    for tag, key in fam_keys.items():
        arr, _ = product_full(product, key, "ls")
        fam[tag] = arr
    lensed = {}
    for tag in ("TT", "EE", "TE"):
        arr, _ = product_full(product, f"Cl_{tag}_lens_uK2", "ls_lensed")
        lensed[tag] = arr

    A = {}
    for tag in ("TT", "EE", "TE"):
        if len(fam[tag]) <= LMAX or len(gnl[tag]) <= LMAX or len(glin[tag]) <= LMAX:
            raise RuntimeError(f"χ²: не хватает l до {LMAX} для {tag}")
        if tag in ("TT", "EE"):
            den = glin[tag][2:LMAX + 1]
            if np.any(den <= 0.0):
                raise RuntimeError(f"χ²: non-positive GR_lin {tag}")
            a = np.full(LMAX + 1, np.nan)
            a[2:] = gnl[tag][2:LMAX + 1] * fam[tag][2:LMAX + 1] / den
        else:
            a = np.full(LMAX + 1, np.nan)
            a[2:] = gnl[tag][2:LMAX + 1] + fam[tag][2:LMAX + 1] - glin[tag][2:LMAX + 1]
        if not np.all(np.isfinite(a[2:])):
            raise RuntimeError(f"χ²: non-finite A {tag}")
        A[tag] = a

    B = {}
    for tag in ("TT", "EE", "TE"):
        if len(lensed[tag]) <= LMAX:
            raise RuntimeError(f"χ²: не хватает lensed l до {LMAX} для {tag}")
        b = np.full(LMAX + 1, np.nan)
        b[2:] = lensed[tag][2:LMAX + 1]
        if not np.all(np.isfinite(b[2:])):
            raise RuntimeError(f"χ²: non-finite B {tag}")
        B[tag] = b

    modelA = np.array([PL.bin_model(A[tag], tag, j, blmin, blmax, w)
                       for tag, j in sel], dtype=float)
    modelB = np.array([PL.bin_model(B[tag], tag, j, blmin, blmax, w)
                       for tag, j in sel], dtype=float)
    modelNL = np.array([PL.bin_model(gnl[tag], tag, j, blmin, blmax, w)
                        for tag, j in sel], dtype=float)
    modelLIN = np.array([PL.bin_model(glin[tag], tag, j, blmin, blmax, w)
                         for tag, j in sel], dtype=float)
    if (np.any(~np.isfinite(modelA)) or np.any(~np.isfinite(modelB))
            or np.any(~np.isfinite(modelNL))):
        raise RuntimeError("χ²: non-finite binned model")

    def chi2_vec(v, idx=None):
        if idx is None:
            idx = rows
        idx = np.asarray(idx, dtype=int)
        d = xx[idx] - v[idx]
        cc = cv[np.ix_(idx, idx)]
        return float(d @ np.linalg.solve(cc, d))

    def check_control(name, idx, frozen):
        got = chi2_vec(modelNL, idx)
        if frozen is None:
            return got, None
        relerr = abs(got - frozen) / max(1.0, abs(frozen))
        if relerr > 1e-9:
            raise RuntimeError(
                f"χ²(GR,NL) control mismatch {name}: recomputed={got} "
                f"frozen={frozen} relerr={relerr:.3e}")
        return got, {"recomputed": got, "frozen": float(frozen), "rel_err": relerr}

    def pack(idx):
        idx = np.asarray(idx, dtype=int)
        qA = chi2_vec(modelA, idx)
        qNL = chi2_vec(modelNL, idx)
        qLIN = chi2_vec(modelLIN, idx)
        d = xx[idx] - modelA[idx]
        pullA = d / ss[idx]
        pullNL = (xx[idx] - modelNL[idx]) / ss[idx]
        return {
            "bins": int(len(idx)),
            "chi2_A": qA,
            "chi2_GR_NL_recomputed": qNL,
            "chi2_GR_lin": qLIN,
            "rms_pull": float(np.sqrt(np.mean(pullA ** 2))) if len(idx) else None,
            "max_abs_pull": float(np.abs(pullA).max()) if len(idx) else None,
            "rms_pull_GR_NL": float(np.sqrt(np.mean(pullNL ** 2))) if len(idx) else None,
            "max_abs_pull_GR_NL": float(np.abs(pullNL).max()) if len(idx) else None,
        }

    domains_idx = {
        "full_613": rows,
        "linear_lmax_le_1000": np.flatnonzero(lmax_bin <= 1000),
        "nonlinear_lmax_gt_1000": np.flatnonzero(lmax_bin > 1000),
        "lmax_le_1500": np.flatnonzero(lmax_bin <= 1500),
    }
    for name, idx in domains_idx.items():
        exp = DOMAIN_THRESHOLDS[name]["bins"]
        if len(idx) != exp:
            raise RuntimeError(f"χ²: domain {name}: {len(idx)}, expected {exp}")

    frozen_full_chi = float(control_meta["chi2_GR_NL"])
    frozen_dom = control_meta["domains"]

    domains = {}
    for name, idx in domains_idx.items():
        frozen = frozen_dom[name]["chi2"] if name in frozen_dom else None
        got_nl, chk = check_control(name, idx, frozen)
        qA = chi2_vec(modelA, idx)
        delta = qA - frozen if frozen is not None else qA - got_nl
        thr = DOMAIN_THRESHOLDS[name]
        if thr["pass"] is None:
            status = "NO_THRESHOLD"
        elif delta <= thr["pass"]:
            status = "PASS"
        elif delta <= thr["tension"]:
            status = "TENSION"
        else:
            status = "FAIL"
        pack_d = pack(idx)
        pack_d.update({
            "chi2_GR_NL_frozen": float(frozen) if frozen is not None else None,
            "chi2_GR_NL_check": chk,
            "delta_chi2": float(delta),
            "delta_chi2_definition": "chi2(A) - chi2(GR,NL frozen)",
            "thresholds": thr,
            "status": status,
            "negative_delta_not_failure": bool(delta < 0.0),
            "family_better_than_GR": bool(delta < 0.0),
            "preference_family_over_GR_lt_minus_175": bool(delta < -175.0),
            "chi2_per_bin_A": qA / len(idx),
            "chi2_per_bin_GR_NL": (float(frozen) / len(idx)) if frozen is not None else None,
        })
        domains[name] = pack_d

    # Пересчёт полного контроля против замороженного JSON.
    got_full, chk_full = check_control("full_613", rows, frozen_full_chi)

    per_block = {}
    for tag in ("TT", "TE", "EE"):
        idx = np.array([i for i, (t, _) in enumerate(sel) if t == tag])
        frozen = control_meta.get("per_block", {}).get(tag, {}).get("chi2")
        got_nl, chk = check_control(f"block_{tag}", idx, frozen)
        p = pack(idx)
        p["delta_chi2"] = float(p["chi2_A"] - got_nl)
        p["chi2_GR_NL_frozen"] = float(frozen) if frozen is not None else None
        p["chi2_GR_NL_check"] = chk
        per_block[tag] = p

    bands = {}
    for lo, hi in CHI2_BANDS:
        idx = np.flatnonzero((lcent_bin >= lo) & (lcent_bin <= hi))
        if len(idx):
            frozen = control_meta.get("bands", {}).get(f"{lo}-{hi}", {}).get("chi2")
            got_nl, chk = check_control(f"band_{lo}_{hi}", idx, frozen)
            p = pack(idx)
            p["delta_chi2"] = float(p["chi2_A"] - got_nl)
            p["chi2_GR_NL_frozen"] = float(frozen) if frozen is not None else None
            p["chi2_GR_NL_check"] = chk
            bands[f"{lo}-{hi}"] = p

    # Блоки в линейном домене (114/114/114) для правила EE.
    lin_idx = domains_idx["linear_lmax_le_1000"]
    linear_blocks = {}
    for tag in ("TT", "TE", "EE"):
        idx = np.array([i for i in lin_idx if sel[int(i)][0] == tag], dtype=int)
        if len(idx) != 114:
            raise RuntimeError(f"χ²: linear block {tag}: {len(idx)} != 114")
        qA = chi2_vec(modelA, idx)
        qNL = chi2_vec(modelNL, idx)
        qLIN = chi2_vec(modelLIN, idx)
        pullA = (xx[idx] - modelA[idx]) / ss[idx]
        pullNL = (xx[idx] - modelNL[idx]) / ss[idx]
        linear_blocks[tag] = {
            "bins": 114, "chi2_A": qA, "chi2_GR_NL": qNL,
            "chi2_GR_lin": qLIN, "delta_chi2": float(qA - qNL),
            "rms_pull": float(np.sqrt(np.mean(pullA ** 2))),
            "max_abs_pull": float(np.abs(pullA).max()),
            "rms_pull_GR_NL": float(np.sqrt(np.mean(pullNL ** 2))),
        }
    lin_full_delta = domains["linear_lmax_le_1000"]["delta_chi2"]
    lin_no_ee_idx = np.array([i for i in lin_idx if sel[int(i)][0] != "EE"], dtype=int)
    if len(lin_no_ee_idx) != 228:
        raise RuntimeError(f"χ²: linear without EE: {len(lin_no_ee_idx)} != 228")
    delta_no_ee = chi2_vec(modelA, lin_no_ee_idx) - chi2_vec(modelNL, lin_no_ee_idx)
    contribution_ee = lin_full_delta - delta_no_ee
    share_ee = (contribution_ee / lin_full_delta) if lin_full_delta > 0.0 else None
    block_thr = 2.5 * np.sqrt(2.0 * 114.0)
    tt_lin_pass = bool(linear_blocks["TT"]["delta_chi2"] <= block_thr)
    te_lin_pass = bool(linear_blocks["TE"]["delta_chi2"] <= block_thr)
    ee_rule_trigger = bool(
        domains["linear_lmax_le_1000"]["status"] != "PASS"
        and tt_lin_pass and te_lin_pass
        and lin_full_delta > 0.0
        and share_ee is not None and share_ee > 0.80
    )

    # Вклады бинов: pull_A, pull_GR_NL, диагональная разность pull^2.
    pullA_all = (xx - modelA) / ss
    pullNL_all = (xx - modelNL) / ss
    delta_pull_sq = pullA_all ** 2 - pullNL_all ** 2
    all_bins = []
    for i in range(613):
        tag, j = sel[i]
        lwin = PL.window_l(tag, j, blmin, blmax)[0]
        all_bins.append({
            "row": int(i), "tag": tag, "bin": int(j),
            "l_centroid": float(np.mean(lwin)),
            "l_max": int(lwin.max()),
            "data": float(xx[i]),
            "model_A": float(modelA[i]),
            "model_GR_NL": float(modelNL[i]),
            "model_GR_lin": float(modelLIN[i]),
            "pull_A": float(pullA_all[i]),
            "pull_GR_NL": float(pullNL_all[i]),
            "delta_pull_sq": float(delta_pull_sq[i]),
        })
    top_pull = sorted(all_bins, key=lambda r: -abs(r["pull_A"]))[:12]
    top_delta_pull = sorted(all_bins, key=lambda r: -abs(r["delta_pull_sq"]))[:12]
    order = np.argsort(-np.abs(pullA_all))
    top = []
    for i in order[:12]:
        row = all_bins[int(i)]
        top.append({
            "tag": row["tag"], "bin": row["bin"],
            "l_centroid": row["l_centroid"], "l_max": row["l_max"],
            "row": int(row["row"]), "data": row["data"],
            "model_A": row["model_A"], "model_GR_NL": row["model_GR_NL"],
            "model_GR_lin": row["model_GR_lin"],
            "pull_A": row["pull_A"], "pull_GR_NL": row["pull_GR_NL"],
            "delta_pull_sq": row["delta_pull_sq"],
        })

    # Итоговый вердикт по §5 и правилу EE.  Он не заменяет отчёт;
    # при нарушении A/B выставляется WITHHELD в блоке verdicts.
    # Правило EE (уточнение 16.12.2026): если TT/TE проходят, share_EE > 0,8
    # и линейный домен не PASS, вердикт именно линейного домена заменяется
    # на EE_SOURCE_LIMITS (не исключение модели).  При TENSION линейного
    # домена итог остаётся TENSION (не PASS), но с явной пометкой EE.
    lin_status = domains["linear_lmax_le_1000"]["status"]
    full_status = domains["full_613"]["status"]
    nonlin_status = domains["nonlinear_lmax_gt_1000"]["status"]
    decision = decide_verdict(lin_status, full_status, nonlin_status,
                              ee_rule_trigger)
    verdict_core = decision["verdict_core"]
    verdict_code = decision["verdict_code"]
    linear_effective_status = decision["linear_domain_effective_status"]

    # Устойчивость χ² для варианта B (амендация A/B 17.12.2026):
    # те же 613 бинов, ковариация, домены и пороги; только статусы и триггер.
    def _status_from_delta(delta: float, name: str) -> str:
        thr = DOMAIN_THRESHOLDS[name]
        if thr["pass"] is None:
            return "NO_THRESHOLD"
        if delta <= thr["pass"]:
            return "PASS"
        if delta <= thr["tension"]:
            return "TENSION"
        return "FAIL"

    b_domains = {}
    for name, idx_d in domains_idx.items():
        frozen = frozen_dom[name]["chi2"] if name in frozen_dom else None
        got_nl, chk = check_control(f"B_{name}", idx_d, frozen)
        qB = chi2_vec(modelB, idx_d)
        deltaB = qB - frozen if frozen is not None else qB - got_nl
        b_domains[name] = {
            "bins": int(len(idx_d)),
            "chi2_B": qB,
            "chi2_GR_NL_frozen": float(frozen) if frozen is not None else None,
            "chi2_GR_NL_recomputed": got_nl,
            "chi2_GR_NL_check": chk,
            "delta_chi2_B": float(deltaB),
            "thresholds": DOMAIN_THRESHOLDS[name],
            "status": _status_from_delta(deltaB, name),
        }
    b_linear_blocks = {}
    for tag in ("TT", "TE", "EE"):
        idx_b = np.array([i for i in lin_idx if sel[int(i)][0] == tag], dtype=int)
        qB = chi2_vec(modelB, idx_b)
        qNL = chi2_vec(modelNL, idx_b)
        b_linear_blocks[tag] = {
            "bins": 114, "chi2_B": qB, "chi2_GR_NL": qNL,
            "delta_chi2_B": float(qB - qNL),
            "pass_2.5sigma_block": bool(qB - qNL <= block_thr),
        }
    linB_delta = b_domains["linear_lmax_le_1000"]["delta_chi2_B"]
    delta_no_ee_B = chi2_vec(modelB, lin_no_ee_idx) - chi2_vec(modelNL, lin_no_ee_idx)
    contribution_ee_B = linB_delta - delta_no_ee_B
    share_ee_B = (contribution_ee_B / linB_delta) if linB_delta > 0.0 else None
    ttB = b_linear_blocks["TT"]["pass_2.5sigma_block"]
    teB = b_linear_blocks["TE"]["pass_2.5sigma_block"]
    ee_rule_trigger_B = bool(
        b_domains["linear_lmax_le_1000"]["status"] != "PASS"
        and ttB and teB and linB_delta > 0.0
        and share_ee_B is not None and share_ee_B > 0.80
    )
    robustness_B = {
        "domains": b_domains,
        "linear_domain_blocks": b_linear_blocks,
        "linear_domain_without_EE": {
            "bins": 228,
            "chi2_B": float(chi2_vec(modelB, lin_no_ee_idx)),
            "chi2_GR_NL": float(chi2_vec(modelNL, lin_no_ee_idx)),
            "delta_chi2_B": float(delta_no_ee_B),
            "leave_out_contribution_EE": float(contribution_ee_B),
            "share_EE": share_ee_B,
            "block_threshold_2.5sigma_114": float(block_thr),
            "TT_block_pass": bool(ttB),
            "TE_block_pass": bool(teB),
            "EE_rule_trigger": ee_rule_trigger_B,
        },
        "delta_chi2_B_minus_A": {
            name: float(b_domains[name]["delta_chi2_B"] - domains[name]["delta_chi2"])
            for name in domains_idx
        },
        "statuses_match_A_B": bool(all(
            b_domains[name]["status"] == domains[name]["status"]
            for name in domains_idx)),
        "EE_rule_trigger_match": bool(ee_rule_trigger_B == ee_rule_trigger),
    }

    chi2_out = {
        "likelihood": "plik_lite_v22_TTTEEE",
        "bins_total": 613,
        "lmax_model": LMAX,
        "dof": 613,
        "control_json": rel(control_json_path),
        "control_domains": {
            k: {"chi2": control_meta["domains"][k]["chi2"],
                "bins": control_meta["domains"][k]["bins"]}
            for k in control_meta["domains"]
        },
        "chi2_GR_NL_frozen": frozen_full_chi,
        "chi2_GR_NL_recomputed": got_full,
        "chi2_GR_NL_check": chk_full,
        "chi2_GR_lin_control": float(control_meta["chi2_GR_lin"]),
        "chi2_GR_lin_per_dof": float(control_meta["chi2_per_dof_GR_lin"]),
        "chi2_A_full": float(domains["full_613"]["chi2_A"]),
        "chi2_A_per_dof": float(domains["full_613"]["chi2_A"] / 613.0),
        "delta_chi2_full": float(domains["full_613"]["delta_chi2"]),
        "domains": domains,
        "per_block": per_block,
        "bands": bands,
        "linear_domain_blocks": linear_blocks,
        "robustness_B": robustness_B,
        "linear_domain_without_EE": {
            "bins": 228,
            "chi2_A": float(chi2_vec(modelA, lin_no_ee_idx)),
            "chi2_GR_NL": float(chi2_vec(modelNL, lin_no_ee_idx)),
            "delta_chi2": float(delta_no_ee),
            "delta_chi2_full_342": float(lin_full_delta),
            "leave_out_contribution_EE": float(contribution_ee),
            "share_EE": share_ee,
            "block_diag_share_EE": (float(linear_blocks["EE"]["delta_chi2"] / lin_full_delta)
                                    if lin_full_delta != 0.0 else None),
            "block_threshold_2.5sigma_114": float(block_thr),
            "TT_block_pass": tt_lin_pass,
            "TE_block_pass": te_lin_pass,
            "EE_rule_trigger": ee_rule_trigger,
            "rule": ("TT/TE block delta <= 2.5*sqrt(2*114); leave-out "
                     "share_EE > 0.80; linear domain not PASS"),
        },
        "rms_pull_A": float(np.sqrt(np.mean(pullA_all ** 2))),
        "max_abs_pull_A": float(np.abs(pullA_all).max()),
        "max_abs_pull_A_bin": [top[0]["tag"], top[0]["bin"]],
        "max_abs_pull_A_l": top[0]["l_centroid"],
        "rms_pull_GR_NL": float(np.sqrt(np.mean(pullNL_all ** 2))),
        "max_abs_pull_GR_NL": float(np.abs(pullNL_all).max()),
        "ratio_median_A_over_data": float(np.median(modelA / xx)),
        "top_pulls_A": top,
        "top_delta_pull_sq": top_delta_pull,
        "all_bins": all_bins,
        "linear_domain_effective_status": linear_effective_status,
        "verdict_core": verdict_core,
        "verdict_code": verdict_code,
        "verdict_rules_note": ("пороги 2.5σ/5σ из таблицы §3; отрицательный "
                               "Δχ² не провал; Δχ² < -175 — предпочтение "
                               "семьи с оговоркой о разном фоне, без открытия"),
    }
    return chi2_out, A, {"domains_idx": domains_idx, "sel": sel,
                         "modelA": modelA, "modelNL": modelNL,
                         "modelLIN": modelLIN}, {"ab_ok": None}


def verdict_block(chi2: dict, p1: dict, p2: dict, p3: dict, ab: dict) -> dict:
    code = chi2["verdict_code"]
    core = chi2["verdict_core"]
    withheld = None
    if not ab["ab_ok"]:
        withheld = "A/B inconsistency: вердикт по χ² не выносится (пререгистрация 2.15, §2)"
        code = "WITHHELD_AB"
        core = withheld
    return {
        "final_code": code,
        "final_verdict": core,
        "withheld": withheld,
        "domain_statuses": {
            "full_613": chi2["domains"]["full_613"]["status"],
            "linear_lmax_le_1000": chi2["domains"]["linear_lmax_le_1000"]["status"],
            "linear_lmax_le_1000_effective": chi2["linear_domain_effective_status"],
            "nonlinear_lmax_gt_1000": chi2["domains"]["nonlinear_lmax_gt_1000"]["status"],
            "lmax_le_1500": chi2["domains"]["lmax_le_1500"]["status"],
        },
        "delta_chi2": {
            "full_613": chi2["domains"]["full_613"]["delta_chi2"],
            "linear_lmax_le_1000": chi2["domains"]["linear_lmax_le_1000"]["delta_chi2"],
            "nonlinear_lmax_gt_1000": chi2["domains"]["nonlinear_lmax_gt_1000"]["delta_chi2"],
            "lmax_le_1500": chi2["domains"]["lmax_le_1500"]["delta_chi2"],
        },
        "flags": {
            "preference_family_over_GR_full_lt_-175":
                chi2["domains"]["full_613"]["preference_family_over_GR_lt_minus_175"],
            "p1_numeric_pass": p1["numeric_pass"],
            "p1_dc0_numeric_pass": p1["p1_dc0"]["p1_full"]["numeric_pass"],
            "p1_family_camb_applicable": p1["p1_family"]["applicable"],
            "p2_numeric_pass": p2["numeric_pass"],
            "p3_pass": p3["pass"],
            "ab_ok": ab["ab_ok"],
            "ab_operator_ok": ab["operator_ok"],
            "ab_chi2_robustness_ok": ab["chi2_robustness_ok"],
            "ee_rule_trigger": chi2["linear_domain_without_EE"]["EE_rule_trigger"],
        },
    }


def validate_final_product(product: dict) -> dict:
    """Финальный продукт — только merge 2708 + 71-точечный хвост."""
    if "lmax" not in product:
        raise RuntimeError("в продукте нет lmax — это не финальный merge-продукт")
    lmax = int(np.asarray(product["lmax"]).item())
    if lmax != 2708:
        raise RuntimeError(f"финальный продукт должен иметь lmax=2708, а тут {lmax}")
    ls = np.asarray(product["ls"], dtype=int)
    if ls.min() != 2 or ls.max() != 2708 or len(ls) != 2707:
        raise RuntimeError(f"ls продукта {ls.min()}..{ls.max()} len={len(ls)}, ожидалось 2..2708 len=2707")
    ls_lens = np.asarray(product["ls_lensed"], dtype=int)
    if ls_lens.min() != 2 or ls_lens.max() != 2508 or len(ls_lens) != 2507:
        raise RuntimeError(f"ls_lensed {ls_lens.min()}..{ls_lens.max()} len={len(ls_lens)}")
    if "ks" not in product or len(np.asarray(product["ks"])) != 2267:
        raise RuntimeError("в продукте нет полной блочной сетки из 2267 точек")
    ks_block = np.asarray(product["ks"], dtype=float)
    if "ks_tail" not in product or "PH_tail" not in product:
        raise RuntimeError("в продукте нет полей хвоста ks_tail/PH_tail")
    ks_tail = np.asarray(product["ks_tail"], dtype=float)
    ph_tail = np.asarray(product["PH_tail"], dtype=float)
    if len(ks_tail) != 71:
        raise RuntimeError(f"хвост должен содержать 71 точку, а тут {len(ks_tail)}")
    if ph_tail.shape != (71, 2707):
        raise RuntimeError(f"PH_tail.shape={ph_tail.shape}, ожидалось (71, 2707)")
    if not (np.all(np.isfinite(ks_tail)) and np.all(np.isfinite(ph_tail))):
        raise RuntimeError("хвост содержит non-finite значения")
    if float(ks_tail[0]) <= float(ks_block[-1]):
        raise RuntimeError(
            f"хвост начинается на k={ks_tail[0]:.6g} <= конца блока {ks_block[-1]:.6g}")
    if np.any(np.diff(ks_tail) <= 0.0):
        raise RuntimeError("сетка хвоста не строго возрастает")
    tail_tag = ""
    if "tail_tag" in product:
        tail_tag = str(np.asarray(product["tail_tag"]).item())
    if not tail_tag:
        raise RuntimeError("tail_tag пуст — продукт без слияния хвоста")
    excluded = (np.asarray(product["excluded"], dtype=int).tolist()
                if "excluded" in product else [])
    if excluded != [87, 88, 89]:
        raise RuntimeError(f"excluded={excluded}, ожидалось [87, 88, 89]")
    return {
        "lmax": lmax, "lmax_lensed": int(ls_lens.max()),
        "tail_tag": tail_tag,
        "tail_sha256": (str(np.asarray(product["tail_sha256"]).item())
                        if "tail_sha256" in product else ""),
        "n_tail": int(len(ks_tail)),
        "tail_k_min": float(ks_tail.min()),
        "tail_k_max": float(ks_tail.max()),
        "excluded": excluded,
        "final_product_checks_pass": True,
    }


def hash_checks(args) -> dict:
    diag_info = file_info(args.diag_summary)
    return {
        "product": file_info(args.product),
        "p2_ref": check_hash_against_json(args.p2_ref, args.p2_json, ("file",)),
        "gr_nl": check_hash_against_json(args.gr_nl, args.control_json,
                                        ("files", "GR_NL")),
        "gr_lin": check_hash_against_json(args.gr_lin, args.control_json,
                                         ("files", "GR_lin")),
        "p1_dc0_ref": {
            "file": file_info(args.p1_dc0_ref),
            "expected_sha256": EXPECTED_P1_DC0_REF_SHA,
            "ok": bool(file_info(args.p1_dc0_ref)["sha256"] == EXPECTED_P1_DC0_REF_SHA),
        },
        "p1_dc0_check_json": file_info(args.p1_dc0_check),
        "diag_summary": {
            "file": diag_info,
            "expected_sha256": EXPECTED_DIAG_SUMMARY_SHA,
            "ok": bool(diag_info["sha256"] == EXPECTED_DIAG_SUMMARY_SHA),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--product", type=Path, default=DEFAULT_PRODUCT)
    ap.add_argument("--p1-dc0-check", type=Path, default=P1_DC0_JSONCHECK)
    ap.add_argument("--p1-dc0-product", type=Path, default=P1_DC0_PRODUCT)
    ap.add_argument("--p1-dc0-ref", type=Path, default=P1_DC0_REF)
    ap.add_argument("--diag-summary", type=Path, default=DIAG_SUMMARY)
    ap.add_argument("--p2-ref", type=Path, default=P2_REF)
    ap.add_argument("--p2-json", type=Path, default=P2_JSON)
    ap.add_argument("--gr-nl", type=Path, default=GR_NL)
    ap.add_argument("--gr-lin", type=Path, default=GR_LIN)
    ap.add_argument("--control-json", type=Path, default=CONTROL_JSON)
    ap.add_argument("--allow-nonfinal", action="store_true",
                    help="только для внутренних тестов: не проверять финальный хвост 2708+71")
    ap.add_argument("--json-out", type=Path, default=None)
    args = ap.parse_args()
    t0 = time.time()
    for path in (args.product, args.p1_dc0_check, args.p1_dc0_product,
                 args.p1_dc0_ref, args.diag_summary, args.p2_ref, args.gr_nl,
                 args.gr_lin, args.control_json):
        if not path.exists():
            raise SystemExit(f"нет файла: {path}")

    with np.load(args.product, allow_pickle=True) as z:
        product = {k: z[k] for k in z.files}
    final_product = None
    if not args.allow_nonfinal:
        final_product = validate_final_product(product)

    hashes = hash_checks(args)
    bad = []
    if hashes["product"]["sha256"] != EXPECTED_PRODUCT_SHA:
        bad.append(f"product: sha256 {hashes['product']['sha256']} != {EXPECTED_PRODUCT_SHA}")
    for name in ("p2_ref", "gr_nl", "gr_lin"):
        h = hashes[name]
        if h.get("ok") is False:
            bad.append(f"{name}: sha256 {h['npz']['sha256']} != {h['expected_sha256']}")
    if hashes["p2_ref"]["npz"]["sha256"] != EXPECTED_P2_REF_SHA:
        bad.append("p2_ref: sha256 != замороженный")
    if hashes["gr_nl"]["npz"]["sha256"] != EXPECTED_GR_NL_SHA:
        bad.append("gr_nl: sha256 != замороженный")
    if hashes["gr_lin"]["npz"]["sha256"] != EXPECTED_GR_LIN_SHA:
        bad.append("gr_lin: sha256 != замороженный")
    if not hashes["p1_dc0_ref"]["ok"]:
        bad.append("p1_dc0_ref: sha256 != замороженный")
    if not hashes["diag_summary"]["ok"]:
        bad.append("diag_summary: sha256 != замороженный")
    if bad:
        raise RuntimeError("hash check failed: " + "; ".join(bad))

    p1 = calc_p1_amended(args.p1_dc0_check, args.p1_dc0_product, args.p1_dc0_ref)
    p2, p3 = calc_p2_p3(product, args.p2_ref)
    chi2, _, _, _ = calc_chi2(product, args.gr_nl, args.gr_lin, args.control_json)
    ab, _ = calc_ab_amended(product, args.gr_nl, args.gr_lin,
                            args.diag_summary, chi2)
    verdicts = verdict_block(chi2, p1, p2, p3, ab)

    out = {
        "status": "prereg 2.15 lensed spectrum and chi2 verdict (amendments 2026-12-17)",
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "elapsed_sec": time.time() - t0,
        "script": rel(Path(__file__)),
        "script_sha256": sha256_file(Path(__file__)),
        "prereg": rel(PREREG),
        "prereg_sha256": sha256_file(PREREG) if PREREG.exists() else None,
        "addendum": rel(ADDENDUM),
        "addendum_sha256": sha256_file(ADDENDUM) if ADDENDUM.exists() else None,
        "tracing": rel(TRACING),
        "tracing_sha256": sha256_file(TRACING) if TRACING.exists() else None,
        "amendments": {
            "P1": file_info(AMEND_P1),
            "AB": file_info(AMEND_AB),
        },
        "inputs": hashes,
        "final_product": final_product,
        "P1": p1,
        "P2": p2,
        "P3": p3,
        "A_B": ab,
        "chi2": chi2,
        "verdicts": verdicts,
        "notes": [
            "Числа семьи 2708+хвост открываются только после G4 и слияния хвоста.",
            "P1: вердикт по dc=0-контролю против same-physics CAMB; для dc=0.06 CAMB-сравнение неприменимо.",
            "P2 — предсказание линейного конвейера B; провал при l>1000 ожидаем; порог не меняется.",
            "A/B: прямая валидация оператора + совпадение χ²-статусов A и B; старая метрика — диагностика.",
            "χ² — гибрид A против замороженного контроля GR,NL того же конвейера.",
            "Пороги, домены, бины и полосы не менялись; старые JSON/скрипт 16.12 не перезаписаны.",
        ],
    }
    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        tmp = args.json_out.with_name(args.json_out.name + ".tmp")
        tmp.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
        tmp.replace(args.json_out)

    print("=== Входы и проверки ===")
    print(f"  product: {hashes['product']['path']} size={hashes['product']['size']} "
          f"sha256={hashes['product']['sha256']}")
    for key in ("p2_ref", "gr_nl", "gr_lin"):
        h = hashes[key]
        print(f"  {key}: {h['npz']['path']} sha256={h['npz']['sha256']} "
              f"hash_ok={h.get('ok')}")
    print(f"  p1_dc0_ref: {hashes['p1_dc0_ref']['file']['path']} "
          f"sha256={hashes['p1_dc0_ref']['file']['sha256']} "
          f"hash_ok={hashes['p1_dc0_ref']['ok']}")
    print(f"  diag_summary: {hashes['diag_summary']['file']['path']} "
          f"sha256={hashes['diag_summary']['file']['sha256']} "
          f"hash_ok={hashes['diag_summary']['ok']}")
    print(f"  p1_dc0_check_json: {hashes['p1_dc0_check_json']['path']} "
          f"sha256={hashes['p1_dc0_check_json']['sha256']}")
    if final_product is not None:
        print(f"  final product checks: lmax={final_product['lmax']} "
              f"tail_n={final_product['n_tail']} tail_tag={final_product['tail_tag']} "
              f"tail_k={final_product['tail_k_min']:.5f}..{final_product['tail_k_max']:.5f} "
              f"excluded={final_product['excluded']}")
    else:
        print("  ВНИМАНИЕ: --allow-nonfinal, проверка финального хвоста пропущена")

    print("\n=== P1 (амендация 17.12.2026): dc=0-контроль против same-physics CAMB ===")
    dc0 = p1["p1_dc0"]
    pf = dc0["p1_full"]
    print(f"  dc=0 check: {dc0['check_json']['path']} sha256={dc0['check_json']['sha256']}")
    print(f"  product dc=0: sha256={dc0['product']['sha256']} size={dc0['product']['size']}")
    print(f"  done={dc0['block_done']} formula_rel_diff={dc0['formula_rel_diff']}")
    print(f"  D1 band_max={pf['domain1_band_max_pct']:.6f}% (0.5%), "
          f"D2 band_max={pf['domain2_band_max_pct']:.6f}% (1.0%)")
    print(f"  pt_max_low={pf['point_max_low_pct']:.6f}% (1.0%), "
          f"pt_max_high={pf['point_max_high_pct']:.6f}% (1.5%), "
          f"global_max={pf['point_max_global_pct']:.6f}% at L={pf['L_at_point_max_global']}")
    print(f"  R2500={pf['ratio_L2500']:.8f} ok={pf['R2500_ok']} "
          f"sign_changes={pf['sign_changes_gt_1e-5']} bands_failed={pf['bands_failed']}")
    print(f"  P1 dc0 numeric_pass={p1['numeric_pass']} status={p1['status']}")
    print(f"  P1 family CAMB applicable={p1['p1_family']['applicable']} "
          f"status={p1['p1_family']['status']}")
    pe = dc0.get("p1_excl_87_88_89")
    if pe:
        print(f"  diagnostic excl [87,88,89]: numeric_pass={pe['numeric_pass']} "
              f"D1={pe['domain1_band_max_pct']:.6f}% D2={pe['domain2_band_max_pct']:.6f}% "
              f"pt_low={pe['point_max_low_pct']:.6f}% pt_high={pe['point_max_high_pct']:.6f}%")

    print("\n=== P2: линзированный спектр B против P2-эталона ===")
    print(f"  alpha_lensed: TT={p2['alpha_lensed_pct']['TT']:+.4f}%, "
          f"EE={p2['alpha_lensed_pct']['EE']:+.4f}%")
    for tag in ("TT", "EE"):
        for dom in ("D1", "D2"):
            x = p2[tag][dom]
            print(f"  {tag} {dom}: pt_max={x['pt_max_pct']:.4f}% "
                  f"(l={x['pt_max_l']}), band_max={x['band_max_abs_pct']:.4f}%, "
                  f"band_mean_abs={x['band_mean_abs_pct']:.4f}%")
    print(f"  TT pass={p2['TT_pass']}; EE special pass={p2['EE_special_pass']} "
          f"(alpha_pass={p2['EE']['alpha_pass']}, sign_pass={p2['EE']['sign']['pass']}, "
          f"band≤1% both={p2['EE']['band_max_D1_pct'] <= 1 and p2['EE']['band_max_D2_pct'] <= 1})")
    print(f"  TE zeros={p2['TE']['zeros_30_2400']['n_B']}/{p2['TE']['zeros_30_2400']['n_R']} "
          f"shifts_pass={p2['TE']['zeros_30_2400']['shifts_pass']} "
          f"max|Δα|={p2['TE']['zeros_30_2400']['max_abs_diff_vs_alpha_TT_pct']}; "
          f"sign_mismatches={p2['TE']['sign']['n_mismatches']}; "
          f"amp_D1={p2['TE']['amplitude']['D1']['metric_pct']:.4f}% "
          f"amp_D2={p2['TE']['amplitude']['D2']['metric_pct']:.4f}%")
    print(f"  TE pass={p2['TE_pass']}; P2 numeric_pass={p2['numeric_pass']}")
    print("  P2 TT bands D1: " + " ".join(
        f"{b['mean_pct']:+.3f}" for b in p2["TT"]["D1"]["bands"]))
    print("  P2 TT bands D2: " + " ".join(
        f"{b['mean_pct']:+.3f}" for b in p2["TT"]["D2"]["bands"]))
    print("  P2 raw TT D1: " + " ".join(
        f"{b['mean_pct']:+.3f}" for b in p2["raw_quality"]["TT_raw_D1"]["bands"]))
    print("  P2 raw TT D2: " + " ".join(
        f"{b['mean_pct']:+.3f}" for b in p2["raw_quality"]["TT_raw_D2"]["bands"]))

    print("\n=== P3: alpha_lensed ===")
    print(f"  TT={p3['alpha_lensed_pct']['TT']:+.4f}% pass={p3['TT_pass']}; "
          f"EE={p3['alpha_lensed_pct']['EE']:+.4f}% pass={p3['EE_pass']}; "
          f"P3 pass={p3['pass']}")

    print("\n=== A/B (амендация 17.12.2026): оператор + устойчивость χ² ===")
    op = ab["operator_direct_validation"]
    for lab, node in op["inputs"].items():
        print(f"  operator {lab}: TT={node['TT_band_max_pct']:.5f}% "
              f"EE={node['EE_band_max_pct']:.5f}% "
              f"TE={node['TE_metric_pct']:.5f}% pass={node['pass']} (порог 0.5%)")
    print(f"  operator_ok={ab['operator_ok']}")
    rob = ab["chi2_robustness_A_vs_B"]
    for name in rob["statuses_A"]:
        print(f"  dom {name}: A={rob['statuses_A'][name]} "
              f"B={rob['statuses_B'][name]} "
              f"ΔA={rob['delta_chi2_A'][name]:+.3f} "
              f"ΔB={rob['delta_chi2_B'][name]:+.3f} "
              f"ΔB−ΔA={rob['delta_chi2_B_minus_A'][name]:+.3f}")
    print(f"  statuses_match={rob['statuses_match']} "
          f"EE_trigger_A={rob['EE_rule_trigger_A']} "
          f"EE_trigger_B={rob['EE_rule_trigger_B']} "
          f"EE_trigger_match={rob['EE_rule_trigger_match']} "
          f"robustness_ok={ab['chi2_robustness_ok']}")
    olddiag = ab["hybrid_multiplicative_diagnostic"]
    print(f"  diagnostic старая A/B мультипликативная (не ворота): "
          f"TT={olddiag['TT']['band_max_rel_abs_pct']:.5f}% "
          f"EE={olddiag['EE']['band_max_rel_abs_pct']:.5f}% "
          f"TE={olddiag['TE']['metric_pct']:.5f}% old_ab_ok={olddiag['ab_ok']}")
    print(f"  A/B ok={ab['ab_ok']}")

    print("\n=== χ²: гибрид A против данных plik_lite, 613 бинов ===")
    for name in ("full_613", "linear_lmax_le_1000", "nonlinear_lmax_gt_1000", "lmax_le_1500"):
        d = chi2["domains"][name]
        print(f"  {name} ({d['bins']}): χ²(A)={d['chi2_A']:.6f} "
              f"χ²(GR,NL)={d['chi2_GR_NL_frozen']:.6f} "
              f"Δχ²={d['delta_chi2']:+.6f} status={d['status']}")
    print("  B statuses: " + " ".join(
        f"{name}={chi2['robustness_B']['domains'][name]['status']}"
        f"(Δ={chi2['robustness_B']['domains'][name]['delta_chi2_B']:+.6f})"
        for name in chi2["robustness_B"]["domains"]))
    print(f"  χ²(A)/613={chi2['chi2_A_per_dof']:.6f}; "
          f"rms_pull={chi2['rms_pull_A']:.6f}; "
          f"max|pull|={chi2['max_abs_pull_A']:.6f} "
          f"({chi2['max_abs_pull_A_bin'][0]} bin {chi2['max_abs_pull_A_bin'][1]}, "
          f"l={chi2['max_abs_pull_A_l']:.1f})")
    print("  блоки: " + " ".join(
        f"{t}:χ²={chi2['per_block'][t]['chi2_A']:.3f},Δχ²={chi2['per_block'][t]['delta_chi2']:+.3f}"
        for t in ("TT", "TE", "EE")))
    print("  полосы: " + " ".join(
        f"{b}:χ²={chi2['bands'][b]['chi2_A']:.3f},Δχ²={chi2['bands'][b]['delta_chi2']:+.3f}"
        for b in chi2["bands"]))
    ee_rule = chi2["linear_domain_without_EE"]
    print(f"  EE rule: TT_block={ee_rule['TT_block_pass']} "
          f"TE_block={ee_rule['TE_block_pass']} "
          f"share_EE={ee_rule['share_EE']} "
          f"block_diag_share={ee_rule['block_diag_share_EE']} "
          f"trigger={ee_rule['EE_rule_trigger']}")
    print("\n=== ВЕРДИКТ ===")
    print(f"  code={verdicts['final_code']}")
    print(f"  {verdicts['final_verdict']}")
    print(f"  flags={json.dumps(verdicts['flags'], ensure_ascii=False)}")
    if args.json_out is not None:
        print(f"\nsaved {args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
