"""Диагностика TE-провала P2 на замороженных продуктах (19.12.2026).

Только читает замороженные продукты и официальный JSON вердикта:
  - Linux/Данные-КМВ/cmb11b_cl_family_l2708_20261216_r2.npz
  - Linux/Данные-КМВ/camb_gr_lin_lensed_control_20261216.npz
  - Linux/Отчёты-расчётов/lensed_chi2_verdict_20261218.json
  - Linux/Отчёты-расчётов/prereg_lensed_chi2_20261215.md
  - Linux/Расчётные-машины/Оптимизация/диагностика_20261212/
    p1_разбор_20261217/diag_summary.json (только сверка GR-оператора)

Ничего не перезаписывает и не меняет пороги/определения/вердикт P2.
Печатает один JSON в stdout. P2 остаётся FAIL навсегда по пререгистрации.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from camb.correlations import lensed_cls

HERE = Path(__file__).resolve()
ROOT = HERE.parents[5]
OPT = ROOT / "Linux" / "Расчётные-машины" / "Оптимизация"
sys.path.insert(0, str(OPT))
import compare_family_control as CFC  # noqa: E402

D = ROOT / "Linux" / "Данные-КМВ"
REPORTS = ROOT / "Linux" / "Отчёты-расчётов"

PRODUCT = D / "cmb11b_cl_family_l2708_20261216_r2.npz"
P2_REF = D / "camb_gr_lin_lensed_control_20261216.npz"
VERDICT = REPORTS / "lensed_chi2_verdict_20261218.json"
PREREG = REPORTS / "prereg_lensed_chi2_20261215.md"
DIAG_SUMMARY = (OPT / "диагностика_20261212" / "p1_разбор_20261217"
                / "diag_summary.json")

EXPECTED = {
    "product": "1a29aab686e9ea13d18b8b16a3dfaac9e5ed2fa6bd209d9a023f85fcec722407",
    "p2_ref": "bb97b42cd565898894ca0a28fb37b4fff022dfbbe094fa70230042ec6925daa9",
    "verdict": "6435e89ed42b4bfdf383fce17b4560e83216ee3766adb80a1d414781d76b4222",
    "prereg": "758a91ad817495ffe1ab45f8ff5304103dc1e613b8842681b08d836a49226bbc",
    "diag_summary": "5d9333385e8b5dfa6550ac32a7d746aa9c36408afce825bd0e72887f2e34ba75",
}

LMAX = 2708
LOUT = 2508
LS = np.arange(2, LOUT + 1, dtype=float)


def file_info(path: Path) -> dict:
    h = hashlib.sha256()
    m = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
            m.update(chunk)
    return {
        "path": str(path.relative_to(ROOT)),
        "size": int(path.stat().st_size),
        "sha256": h.hexdigest(),
        "md5": m.hexdigest(),
    }


def check_file(path: Path, expected: str) -> dict:
    out = file_info(path)
    out["expected_sha256"] = expected
    out["ok"] = bool(out["sha256"] == expected)
    return out


def prod_arr(prod, key: str, ls_key: str) -> np.ndarray:
    a = np.asarray(prod[key], dtype=float)
    ll = np.asarray(prod[ls_key], dtype=int)
    full = np.full(LMAX + 1, np.nan)
    full[ll] = a
    return full[2:LOUT + 1]


def ref_arr(ref, key: str) -> np.ndarray:
    a = np.asarray(ref[key], dtype=float)
    ll = np.asarray(ref["ls"], dtype=int)
    full = np.full(LMAX + 1, np.nan)
    full[ll] = a
    return full[2:LOUT + 1]


def lens(TT, EE, TE, pp) -> np.ndarray:
    lsm = np.arange(LMAX + 1, dtype=float)
    fac = lsm * (lsm + 1.0) / (2.0 * np.pi)
    lmax_conv = int(min(8000, LOUT + 50
                        + np.ceil((0.45 * LOUT + 400.0) * 2.0)))
    cls_in = np.zeros((LMAX + 1, 4))
    n = len(TT)
    cls_in[2:2 + n, 0] = TT * fac[2:2 + n]
    cls_in[2:2 + n, 1] = EE * fac[2:2 + n]
    cls_in[2:2 + n, 3] = TE * fac[2:2 + n]
    c = np.zeros(LMAX + 1)
    m = len(pp)
    c[2:2 + m] = ((lsm[2:2 + m] * (lsm[2:2 + m] + 1.0)) ** 2
                  * pp / (2.0 * np.pi))
    out = lensed_cls(
        cls_in, c, lmax=lmax_conv, lmax_lensed=LOUT,
        sampling_factor=2.8, theta_max=np.pi / 16.0,
        use_lensing_template=True, low_l_ee_taper=True,
    )
    return out[2:LOUT + 1, :] / fac[2:LOUT + 1, None]


def te_amp_domain(B, Rs, mask) -> dict:
    lv = LS[mask]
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
    delta = b - q * r
    den = float(np.max(np.abs(r)))
    i = int(np.argmax(np.abs(delta)))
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
        "metric_max_abs_delta_over_max_abs_C": float(
            np.max(np.abs(delta)) / den),
        "metric_pct": 100.0 * float(np.max(np.abs(delta)) / den),
        "threshold_pct": 1.0,
        "pass": bool(float(np.max(np.abs(delta)) / den) <= 0.01),
        "without_smooth_amplitude_pct": 100.0 * float(
            np.max(np.abs(b - r)) / den),
        "local_zero_l": [float(x) for x in
                         lv[np.abs(delta) > 0.99 * np.abs(delta).max()][:5]],
        "l_at_max": int(lv[i]),
        "delta_at_max": float(delta[i]),
        "B_at_max": float(b[i]),
        "R_at_max": float(r[i]),
        "q_at_max": float(q[i]),
    }


def te_metric(b, r, dom=(30, 1000)) -> dict:
    mask = (LS >= dom[0]) & (LS <= dom[1])
    return te_amp_domain(b, r, mask)


def brief(m: dict) -> dict:
    return {k: m[k] for k in (
        "metric_pct", "l_at_max", "max_abs_delta", "max_abs_R_shift",
        "delta_at_max", "q_min", "q_max", "threshold_pct", "pass",
    )}


def zero_crossings(y, lo, hi) -> list[float]:
    out = []
    for i in range(len(LS) - 1):
        y0, y1 = float(y[i]), float(y[i + 1])
        if y0 == 0.0:
            z = float(LS[i])
            if lo < z < hi:
                out.append(z)
            continue
        if y0 * y1 < 0.0:
            z = float(LS[i] - y0 * (LS[i + 1] - LS[i]) / (y1 - y0))
            if lo < z < hi:
                out.append(z)
    return out


def sign_info(b, r, alpha_pct: float) -> dict:
    dom = (LS >= 30) & (LS <= 2500)
    max_abs_r = float(np.max(np.abs(r[dom])))
    threshold = 1e-6 * max_abs_r
    region = dom & (np.abs(r) > threshold)
    mism = region & (np.sign(b) != np.sign(r))
    return {
        "max_abs_R_shift_30_2500": max_abs_r,
        "threshold_abs": threshold,
        "n_points_checked": int(np.sum(region)),
        "n_mismatches": int(np.sum(mism)),
        "mismatch_l": [int(x) for x in LS[mism]],
        "pass": bool(int(np.sum(mism)) == 0),
    }


def raw_rel_pct(a, b, mask) -> float:
    return 100.0 * float(
        np.max(np.abs((a - b)[mask])) / np.max(np.abs(b[mask])))


def scalar(x):
    a = np.asarray(x)
    if a.ndim == 0:
        return a.item()
    return a.tolist()


def main() -> int:
    info = {
        "product": check_file(PRODUCT, EXPECTED["product"]),
        "p2_ref": check_file(P2_REF, EXPECTED["p2_ref"]),
        "verdict": check_file(VERDICT, EXPECTED["verdict"]),
        "prereg": check_file(PREREG, EXPECTED["prereg"]),
        "diag_summary": check_file(DIAG_SUMMARY, EXPECTED["diag_summary"]),
    }
    if not all(v["ok"] for v in info.values()):
        bad = [k for k, v in info.items() if not v["ok"]]
        raise RuntimeError(f"hash mismatch: {bad}")

    verdict = json.loads(VERDICT.read_text(encoding="utf-8"))
    diag_summary = json.loads(DIAG_SUMMARY.read_text(encoding="utf-8"))
    prod = np.load(PRODUCT, allow_pickle=True)
    ref = np.load(P2_REF, allow_pickle=True)

    fam_unl = {
        "TT": prod_arr(prod, "Cl_uK2", "ls"),
        "EE": prod_arr(prod, "Cl_EE_uK2", "ls"),
        "TE": prod_arr(prod, "Cl_TE_uK2", "ls"),
    }
    fam_lens = {
        "TT": prod_arr(prod, "Cl_TT_lens_uK2", "ls_lensed"),
        "EE": prod_arr(prod, "Cl_EE_lens_uK2", "ls_lensed"),
        "TE": prod_arr(prod, "Cl_TE_lens_uK2", "ls_lensed"),
    }
    fam_pp = prod_arr(prod, "Cl_PP_dimless", "ls")
    gr_unl = {tag: ref_arr(ref, f"Cl_GR_lin_unl_{tag}_uK2")
              for tag in ("TT", "EE", "TE")}
    gr_lens = {tag: ref_arr(ref, f"Cl_GR_lin_lens_{tag}_uK2")
               for tag in ("TT", "EE", "TE")}
    gr_pp = ref_arr(ref, "Cl_GR_lin_PP_linear")
    for name, arr in (
        *[(f"fam_unl_{k}", v) for k, v in fam_unl.items()],
        *[(f"fam_lens_{k}", v) for k, v in fam_lens.items()],
        ("fam_pp", fam_pp),
        *[(f"gr_unl_{k}", v) for k, v in gr_unl.items()],
        *[(f"gr_lens_{k}", v) for k, v in gr_lens.items()],
        ("gr_pp", gr_pp),
    ):
        if arr.shape != (LOUT - 1,) or not np.all(np.isfinite(arr)):
            raise RuntimeError(f"bad array {name}: shape={arr.shape}")

    params = json.loads(str(ref["params_json"].item()))
    product_meta = {
        "solver": scalar(prod["solver"]),
        "lmax": int(scalar(prod["lmax"])),
        "lmax_lensed": int(scalar(prod["lmax_lensed"])),
        "lmax_conv": int(scalar(prod["lmax_conv"])),
        "n_uniform": int(scalar(prod["n_uniform"])),
        "a_tc": float(scalar(prod["a_tc"])),
        "a_start": float(scalar(prod["a_start"])),
        "bg_sha256": scalar(prod["bg_sha256"]),
        "tail_tag": scalar(prod["tail_tag"]),
        "tail_sha256": scalar(prod["tail_sha256"]),
        "excluded": scalar(prod["excluded"]),
    }
    ref_meta = {
        k: params.get(k) for k in (
            "background", "bg_sha256", "h", "Om", "nnu", "non_linear",
            "DoLensing", "lmax", "camb_version", "DarkEnergy",
        )
    }

    # Воспроизводим официальное alpha_TT(TT) и R_shift.
    alpha, alpha_rms = CFC.alpha_from_residual(
        LS, fam_lens["TT"], gr_lens["TT"], 150.0, 1000.0, 4)
    alpha_pct = 100.0 * float(alpha)
    R_shift = CFC.resample_signed(LS, gr_lens["TE"], float(alpha))

    B = fam_lens["TE"]
    R = gr_lens["TE"]
    mask_d1 = (LS >= 30) & (LS <= 1000)
    mask_d2 = (LS >= 1000) & (LS <= 2500)
    D1 = te_amp_domain(B, R_shift, mask_d1)
    D2 = te_amp_domain(B, R_shift, mask_d2)

    # Нули TE: официальная процедура 30 < l < 2400, порог 0.10 п.п.
    zB = zero_crossings(B, 30.0, 2400.0)
    zR = zero_crossings(R, 30.0, 2400.0)
    zeros_count_ok = bool(len(zB) == len(zR))
    zero_pairs = []
    zero_diffs = []
    if zeros_count_ok:
        for zb, zr in zip(zB, zR):
            sh = 100.0 * (zb / zr - 1.0)
            row = {"z_B": float(zb), "z_R": float(zr),
                   "shift_pct": float(sh)}
            if zr <= 100.0:
                row["first_zero_note"] = "первый нуль, отдельно, без порога"
            else:
                diff = abs(sh - alpha_pct)
                row["abs_diff_vs_alpha_TT_pct"] = float(diff)
                row["consistent"] = bool(diff <= 0.10)
                zero_diffs.append(float(diff))
            zero_pairs.append(row)
    max_zero_diff = max(zero_diffs, default=None)
    zeros_shifts_ok = bool(
        zeros_count_ok and zero_diffs and all(d <= 0.10 for d in zero_diffs))

    sign = sign_info(B, R_shift, alpha_pct)

    # Оператор и контрфактические варианты (только диагностика).
    B_rec = lens(fam_unl["TT"], fam_unl["EE"], fam_unl["TE"], fam_pp)[:, 3]
    R_rec = lens(gr_unl["TT"], gr_unl["EE"], gr_unl["TE"], gr_pp)[:, 3]
    B_grpp = lens(fam_unl["TT"], fam_unl["EE"], fam_unl["TE"], gr_pp)[:, 3]
    operator_gr_raw_pct = raw_rel_pct(R_rec, R, mask_d1)
    operator_gr_qfit = te_metric(R_rec, R)
    brecalc_raw_pct = raw_rel_pct(B_rec, B, mask_d1)

    variant_pairs = {
        "baseline_B_vs_Rshift": (B, R_shift),
        "B_recalc_vs_Rshift": (B_rec, R_shift),
        "B_grpp_vs_Rshift": (B_grpp, R_shift),
        "B_vs_R_unshifted": (B, R),
        "B_grpp_vs_R_unshifted": (B_grpp, R),
        "fam_unl_vs_gr_unl": (fam_unl["TE"], gr_unl["TE"]),
        "B_grpp_vs_R_recalc": (B_grpp, R_rec),
        "R_recalc_vs_R": (R_rec, R),
    }
    variants = {}
    for name, (b, r) in variant_pairs.items():
        d1 = te_metric(b, r, (30, 1000))
        d2 = te_metric(b, r, (1000, 2500))
        variants[name] = {"D1": brief(d1), "D2": brief(d2)}

    # Точное разложение B - R_shift = c_phi + source + operator + shift.
    c_phi = B - B_grpp
    source = B_grpp - R_rec
    operator = R_rec - R
    shift = R - R_shift
    total = B - R_shift
    closure = total - (c_phi + source + operator + shift)
    closure_max_abs = float(np.max(np.abs(closure)))

    # Разложение в точке максимума D1 (l=40), с членом сглаживания q(l).
    idx40 = int(40 - LS[0])
    lvD = LS[mask_d1]
    uD = np.log(lvD)
    ln_mean = float(np.mean(uD))
    half = 0.5 * float(np.max(uD) - np.min(uD))
    t40 = (np.log(40.0) - ln_mean) / half
    q40 = float(np.polynomial.legendre.legvander(
        np.array([t40]), 4)[0] @ np.asarray(D1["coef"]))
    fit_term = (1.0 - q40) * float(R_shift[idx40])
    delta40 = float(B[idx40] - q40 * R_shift[idx40])
    if D1["l_at_max"] != 40:
        raise RuntimeError(f"L=40 expectation broken: {D1['l_at_max']}")
    if abs(delta40 - D1["delta_at_max"]) > 1e-15:
        raise RuntimeError(
            f"delta40 {delta40} != D1 delta {D1['delta_at_max']}")

    def contribution(value: float) -> dict:
        return {
            "value": float(value),
            "pct_of_max_abs_delta": float(
                100.0 * value / D1["max_abs_delta"]),
        }

    decomposition_l40 = {
        "l": 40,
        "B": float(B[idx40]),
        "R": float(R[idx40]),
        "R_shift": float(R_shift[idx40]),
        "q_l": q40,
        "qR_shift": float(q40 * R_shift[idx40]),
        "raw_total_B_minus_R_shift": contribution(total[idx40]),
        "components_conserve_raw_total": bool(
            abs(total[idx40] - (c_phi[idx40] + source[idx40]
                                + operator[idx40] + shift[idx40])) < 1e-18),
        "raw_closure_value": float(
            total[idx40] - (c_phi[idx40] + source[idx40]
                            + operator[idx40] + shift[idx40])),
        "c_phi_B_minus_Bgrpp": contribution(c_phi[idx40]),
        "source_Bgrpp_minus_Rrec": contribution(source[idx40]),
        "operator_Rrec_minus_R": contribution(operator[idx40]),
        "shift_R_minus_Rshift": contribution(shift[idx40]),
        "smooth_fit_1_minus_q_Rshift": contribution(fit_term),
        "residual_delta_B_minus_qRshift": contribution(delta40),
        "sum_components_to_delta_check": float(
            c_phi[idx40] + source[idx40] + operator[idx40]
            + shift[idx40] + fit_term - delta40),
        "unlensed_fam_TE_l40": float(fam_unl["TE"][idx40]),
        "unlensed_gr_TE_l40": float(gr_unl["TE"][idx40]),
        "unlensed_diff_l40": float(
            fam_unl["TE"][idx40] - gr_unl["TE"][idx40]),
        "unlensed_ratio_minus1_pct_l40": float(
            100.0 * (fam_unl["TE"][idx40] / gr_unl["TE"][idx40] - 1.0)),
    }

    raw_components_d1 = {}
    for name, arr in (
        ("c_phi", c_phi),
        ("source", source),
        ("operator", operator),
        ("shift", shift),
        ("total_raw_B_minus_Rshift", total),
    ):
        seg = arr[mask_d1]
        i = int(np.argmax(np.abs(seg)))
        value = float(seg[i])
        raw_components_d1[name] = {
            "value_at_max": value,
            "l_at_max": int(LS[mask_d1][i]),
            "max_abs": float(np.max(np.abs(seg))),
            "pct_of_max_abs_R_shift": float(
                100.0 * np.max(np.abs(seg)) / D1["max_abs_R_shift"]),
        }

    # Детали двух несовпадений знака около нулей.
    zB_all = zero_crossings(B, 30.0, 2400.0)
    zRs_all = zero_crossings(R_shift, 30.0, 2400.0)

    def nearest_zero(zs, lval):
        if not zs:
            return None, None
        z = min(zs, key=lambda x: abs(x - lval))
        return float(z), float(abs(z - lval))

    mismatch_details = []
    for lval in sign["mismatch_l"]:
        i = int(lval - LS[0])
        nzb, dzb = nearest_zero(zB_all, float(lval))
        nzr, dzr = nearest_zero(zRs_all, float(lval))
        mismatch_details.append({
            "l": int(lval),
            "B": float(B[i]),
            "R_shift": float(R_shift[i]),
            "R": float(R[i]),
            "nearest_zero_B": nzb,
            "distance_B_zero_l": dzb,
            "nearest_zero_R_shift": nzr,
            "distance_R_shift_zero_l": dzr,
        })

    sign_variants = {}
    for name, (b, r) in {
        "baseline": (B, R_shift),
        "B_grpp_vs_Rshift": (B_grpp, R_shift),
        "B_vs_R_unshifted": (B, R),
        "B_recalc_vs_Rshift": (B_rec, R_shift),
    }.items():
        si = sign_info(b, r, alpha_pct)
        sign_variants[name] = {
            "n_mismatches": si["n_mismatches"],
            "mismatch_l": si["mismatch_l"],
            "pass": si["pass"],
        }

    off_te = verdict["P2"]["TE"]
    off_d1 = off_te["amplitude"]["D1"]
    off_d2 = off_te["amplitude"]["D2"]
    checks = {
        "alpha_TT_pct_abs_diff": abs(
            alpha_pct - float(off_te["alpha_TT_pct"])),
        "alpha_residual_rms_abs_diff": abs(
            float(alpha_rms)
            - float(verdict["P2"]["alpha_residual_rms"]["TT"])),
        "D1_metric_pct_abs_diff": abs(
            D1["metric_pct"] - float(off_d1["metric_pct"])),
        "D1_max_abs_delta_abs_diff": abs(
            D1["max_abs_delta"] - float(off_d1["max_abs_delta"])),
        "D1_den_abs_diff": abs(
            D1["max_abs_R_shift"] - float(off_d1["max_abs_R_shift"])),
        "D1_without_fit_pct_abs_diff": abs(
            D1["without_smooth_amplitude_pct"]
            - float(off_d1["without_smooth_amplitude_pct"])),
        "D2_metric_pct_abs_diff": abs(
            D2["metric_pct"] - float(off_d2["metric_pct"])),
        "D2_max_abs_delta_abs_diff": abs(
            D2["max_abs_delta"] - float(off_d2["max_abs_delta"])),
        "D2_den_abs_diff": abs(
            D2["max_abs_R_shift"] - float(off_d2["max_abs_R_shift"])),
        "zero_max_diff_pct_abs_diff": abs(
            float(max_zero_diff)
            - float(off_te["zeros_30_2400"][
                "max_abs_diff_vs_alpha_TT_pct"])),
        "sign_n_points_diff": abs(
            sign["n_points_checked"]
            - int(off_te["sign"]["n_points_checked"])),
        "sign_n_mismatches_diff": abs(
            sign["n_mismatches"] - int(off_te["sign"]["n_mismatches"])),
        "zeros_counts_ok": bool(
            zeros_count_ok
            and len(zB) == int(off_te["zeros_30_2400"]["n_B"])
            and len(zR) == int(off_te["zeros_30_2400"]["n_R"])),
        "zeros_shifts_ok": bool(
            zeros_shifts_ok
            and bool(off_te["zeros_30_2400"]["shifts_pass"])),
        "sign_pass": bool(sign["pass"] == bool(off_te["sign"]["pass"])),
        "D1_pass": bool(D1["pass"] == bool(off_d1["pass"])),
        "D2_pass": bool(D2["pass"] == bool(off_d2["pass"])),
        "TE_pass": bool(off_te["pass"] is False),
        "P2_numeric_pass": bool(verdict["P2"]["numeric_pass"] is False),
        "diag_summary_GR_operator_abs_diff": abs(
            operator_gr_raw_pct
            - float(diag_summary["pipeline_GR"]["TE"]["metric_pct"])),
    }
    max_check_diff = max(
        v for v in checks.values() if isinstance(v, (int, float))
        and not isinstance(v, bool))
    if max_check_diff > 1e-9:
        raise RuntimeError(f"reproduction failed: {checks}")

    out = {
        "diagnostic": "TE P2 failure decomposition on frozen products",
        "date": "2026-12-19",
        "verdict_status": "P2 numeric_pass=False -> FAIL навсегда; не меняется",
        "inputs": info,
        "product_meta": product_meta,
        "p2_ref_meta": ref_meta,
        "reproduction": {
            "alpha_TT_pct": alpha_pct,
            "alpha_residual_rms": float(alpha_rms),
            "zeros": {
                "n_B": len(zB), "n_R": len(zR),
                "counts_equal": zeros_count_ok,
                "max_abs_diff_vs_alpha_TT_pct": max_zero_diff,
                "shifts_pass": zeros_shifts_ok,
                "pairs": zero_pairs,
            },
            "sign": sign,
            "D1": D1,
            "D2": D2,
            "checks_vs_official": checks,
            "max_numeric_check_diff": float(max_check_diff),
        },
        "operator_check": {
            "GR_raw_max_rel_pct_D1": operator_gr_raw_pct,
            "GR_qfit_D1": brief(operator_gr_qfit),
            "B_recalc_raw_max_rel_pct_D1": brecalc_raw_pct,
            "B_recalc_vs_B_qfit": variants["B_recalc_vs_Rshift"]["D1"],
            "diag_summary_GR_ref_pct": float(
                diag_summary["pipeline_GR"]["TE"]["metric_pct"]),
        },
        "variants": variants,
        "decomposition_l40": decomposition_l40,
        "raw_components_D1": raw_components_d1,
        "decomposition_closure_max_abs": closure_max_abs,
        "mismatch_details": mismatch_details,
        "sign_variants": sign_variants,
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
