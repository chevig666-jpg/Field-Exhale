"""Family C_l against the δc = 0 control: criterion 4 of §4.9.

Reads the two spectra written by ``cmb11b_cl.py`` (family and control),
checks the machine rows M4/M5 of the 11.12.2026 addendum on the control
checkpoint, estimates the peak shift ``alpha`` and the binned ratios of
the addendum's T4-T6.  Prints a report and optionally writes JSON.

    python3 compare_family_control.py \
        --family ../../Данные-КМВ/cmb11b_cl_recover_k03_20261211.npz \
        --control ../../Данные-КМВ/cmb11b_cl_family_dc000_k03_20261211.npz \
        --control-checkpoint ../../Данные-КМВ/cmb11b_checkpoint_family_dc000_k03_20261211.npz

The estimator is a shift-and-smooth: control is resampled at
``l / (1 + alpha)``, the log ratio is detrended by a polynomial in
``log l``, and ``alpha`` minimises the residual rms.  The acoustic
oscillations are the signal, the polynomial only removes the smooth
amplitude difference.  Thresholds are the pre-registered ones; the
script never tunes them.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter

ALPHA_RANGE = 0.01
ALPHA_GRID = 401
FIT_RANGE = (150.0, 1000.0)
LOCAL_WINDOWS = ((150.0, 320.0), (380.0, 650.0), (700.0, 1000.0))
PEAK_WINDOWS = ((180.0, 260.0), (480.0, 600.0), (750.0, 870.0))
TE_ZERO_WINDOWS = ((40.0, 70.0), (190.0, 230.0), (380.0, 420.0),
                   (530.0, 570.0), (620.0, 660.0), (830.0, 870.0),
                   (960.0, 1000.0))
BINS = ((200.0, 300.0), (300.0, 500.0), (500.0, 800.0))
P2_ALPHA = 0.0031
P2_TOL = 0.0005
T4_LO, T4_HI = 0.0010, 0.0030
T6_MAX_P2P = 0.0050


def load_cl(path: Path):
    with np.load(path) as d:
        ls = np.asarray(d["ls"], dtype=float)
        out = {
            "TT": np.asarray(d["Cl_uK2"], dtype=float),
            "EE": np.asarray(d["Cl_EE_uK2"], dtype=float),
            "TE": np.asarray(d["Cl_TE_uK2"], dtype=float),
        }
        excluded = (np.asarray(d["excluded"], dtype=int).tolist()
                    if "excluded" in d.files else None)
    return ls, out, excluded


def d_l(ls: np.ndarray, cl: np.ndarray) -> np.ndarray:
    return ls * (ls + 1.0) * cl / (2.0 * np.pi)


def resample(ls: np.ndarray, cl: np.ndarray, alpha: float) -> np.ndarray:
    """Control C_l at the multipoles l / (1 + alpha), log-log cubic."""
    spl = CubicSpline(np.log(ls), np.log(cl), extrapolate=True)
    return np.exp(spl(np.log(ls / (1.0 + alpha))))


def resample_signed(ls: np.ndarray, cl: np.ndarray,
                    alpha: float) -> np.ndarray:
    """Sign-changing C_l at l / (1 + alpha), linear in l."""
    return np.interp(ls / (1.0 + alpha), ls, cl)


def alpha_from_residual(ls: np.ndarray, fam: np.ndarray, ctl: np.ndarray,
                        lo: float, hi: float, deg: int) -> tuple[float, float]:
    m = (ls >= lo) & (ls <= hi)
    x = np.log(ls[m])
    y = np.log(fam[m])

    def rms(a: float) -> float:
        r = y - np.log(resample(ls[m], ctl[m], a))
        coef = np.polyfit(x, r, deg)
        return float(np.sqrt(np.mean((r - np.polyval(coef, x)) ** 2)))

    grid = np.linspace(-ALPHA_RANGE, ALPHA_RANGE, ALPHA_GRID)
    vals = np.array([rms(a) for a in grid])
    i = int(np.argmin(vals))
    a0 = grid[i]
    if 0 < i < len(grid) - 1:
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        den = y0 - 2.0 * y1 + y2
        if den != 0.0:
            a0 += 0.5 * (y0 - y2) / den * (grid[1] - grid[0])
    return float(a0), float(vals[i])


def peak_position(ls: np.ndarray, dl: np.ndarray,
                  lo: float, hi: float) -> float | None:
    m = (ls >= lo) & (ls <= hi)
    if m.sum() < 9:
        return None
    y = savgol_filter(dl[m], 15, 2)
    i = int(np.argmax(y))
    if i == 0 or i == len(y) - 1:
        return None
    x = ls[m]
    y0, y1, y2 = y[i - 1], y[i], y[i + 1]
    den = y0 - 2.0 * y1 + y2
    shift = 0.0 if den == 0.0 else 0.5 * (y0 - y2) / den
    return float(x[i] + shift * (x[i + 1] - x[i]))


def zero_position(ls: np.ndarray, cl: np.ndarray,
                  lo: float, hi: float) -> float | None:
    m = (ls >= lo) & (ls <= hi)
    x = ls[m]
    y = cl[m]
    for i in range(len(y) - 1):
        if y[i] == 0.0:
            return float(x[i])
        if y[i] * y[i + 1] < 0.0:
            return float(x[i] - y[i] * (x[i + 1] - x[i]) / (y[i + 1] - y[i]))
    return None


def ratio_stats(ls: np.ndarray, fam: np.ndarray, ctl: np.ndarray,
                lo: float, hi: float) -> dict:
    m = (ls >= lo) & (ls <= hi)
    r = fam[m] / ctl[m]
    med = float(np.median(r))
    return {
        "lo": lo, "hi": hi, "median_ratio": med,
        "median_pct": 100.0 * (med - 1.0),
        "min_pct": 100.0 * float(np.min(r) - 1.0),
        "max_pct": 100.0 * float(np.max(r) - 1.0),
    }


M6_RMS_TH = 1.3e-7
M6_RMS_EH = 2.2e-7


def m6_rows(control_ckpt: Path, phone_ckpt: Path, index: int) -> dict:
    with np.load(control_ckpt) as c, np.load(phone_ckpt) as p:
        th_c = np.asarray(c["TH"][index], dtype=float)
        eh_c = np.asarray(c["EH"][index], dtype=float)
        th_p = np.asarray(p["TH"][index], dtype=float)
        eh_p = np.asarray(p["EH"][index], dtype=float)
    dth = th_p - th_c
    deh = eh_p - eh_c
    rms_th = float(np.sqrt(np.mean(dth ** 2)))
    rms_eh = float(np.sqrt(np.mean(deh ** 2)))
    return {
        "index": index,
        "max_abs_TH": float(np.max(np.abs(dth))),
        "max_abs_EH": float(np.max(np.abs(deh))),
        "rms_TH": rms_th,
        "rms_EH": rms_eh,
        "bitwise": bool(np.array_equal(th_c, th_p)
                        and np.array_equal(eh_c, eh_p)),
        "pass": rms_th <= M6_RMS_TH and rms_eh <= M6_RMS_EH,
    }


def machine_rows(ckpt: Path, n_expected: int,
                 ref_a_start: float | None = None,
                 ref_a_tc: float | None = None,
                 excluded: list[int] | None = None,
                 ref_excluded: list[int] | None = None) -> dict:
    with np.load(ckpt) as d:
        done = np.asarray(d["done"], dtype=bool)
        th = np.asarray(d["TH"], dtype=float)
        eh = np.asarray(d["EH"], dtype=float)
        a_start = float(d["a_start"]) if "a_start" in d.files else None
        a_tc = float(d["a_tc"]) if "a_tc" in d.files else None
    out = {
        "path": str(ckpt),
        "n": int(len(done)),
        "done": int(done.sum()),
        "expected": n_expected,
        "all_done": bool(len(done) == n_expected and done.all()),
        "finite": bool(np.all(np.isfinite(th)) and np.all(np.isfinite(eh))),
        "rows_87_89": {
            "TH_min": [float(np.min(th[i])) for i in range(87, 90)],
            "TH_max": [float(np.max(th[i])) for i in range(87, 90)],
            "EH_min": [float(np.min(eh[i])) for i in range(87, 90)],
            "EH_max": [float(np.max(eh[i])) for i in range(87, 90)],
            "finite": bool(np.all(np.isfinite(th[87:90]))
                           and np.all(np.isfinite(eh[87:90]))),
            "nonzero": bool(np.all(th[87:90] != 0.0)
                            and np.all(eh[87:90] != 0.0)),
        },
    }
    out["a_start"] = a_start
    out["a_tc"] = a_tc
    settings = True
    if ref_a_start is not None:
        settings &= a_start is not None and np.isclose(
            a_start, ref_a_start, rtol=0.0, atol=1e-18)
    if ref_a_tc is not None:
        settings &= a_tc is not None and np.isclose(
            a_tc, ref_a_tc, rtol=0.0, atol=1e-18)
    out["settings_match"] = bool(settings)
    out["excluded"] = excluded
    out["ref_excluded"] = ref_excluded
    excluded_match = True
    if ref_excluded is not None:
        excluded_match = excluded == ref_excluded
    out["excluded_match"] = bool(excluded_match)
    skip = set(ref_excluded or [])
    outside = [i for i in range(len(done)) if i not in skip]
    out["outside_nonzero"] = all(
        bool(np.any(th[i] != 0.0)) and bool(np.any(eh[i] != 0.0))
        for i in outside)
    out["M4_pass"] = (out["all_done"] and out["finite"]
                      and out["settings_match"] and out["excluded_match"])
    out["M5_pass"] = out["outside_nonzero"]
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", type=Path, required=True)
    ap.add_argument("--control", type=Path, required=True)
    ap.add_argument("--control-checkpoint", type=Path, default=None)
    ap.add_argument("--control-bg", type=Path, default=None)
    ap.add_argument("--phone-checkpoint", type=Path, default=None,
                    help="phone repeat for M6")
    ap.add_argument("--phone-index", type=int, default=1133)
    ap.add_argument("--json", type=Path, default=None)
    args = ap.parse_args()

    ls, fam, fam_excluded = load_cl(args.family)
    lc, ctl, ctl_excluded = load_cl(args.control)
    if not np.array_equal(ls, lc):
        raise SystemExit("family and control multipoles differ")
    ls = ls.astype(float)

    rep: dict = {"family": str(args.family), "control": str(args.control)}

    if args.phone_checkpoint is not None and args.control_checkpoint is not None:
        rep["M6"] = m6_rows(args.control_checkpoint, args.phone_checkpoint,
                            args.phone_index)

    if args.control_checkpoint is not None:
        with np.load(args.family) as fd:
            ref_a_start = (float(fd["a_start"]) if "a_start" in fd.files
                           else None)
            ref_a_tc = float(fd["a_tc"]) if "a_tc" in fd.files else None
            n_expected = int(fd["nk"]) if "nk" in fd.files else len(ls)
        rep["machine"] = machine_rows(args.control_checkpoint, n_expected,
                                      ref_a_start, ref_a_tc, ctl_excluded,
                                      fam_excluded)
    elif ctl_excluded is not None:
        rep["machine"] = {"excluded": ctl_excluded,
                          "ref_excluded": fam_excluded,
                          "excluded_match": ctl_excluded == fam_excluded}

    if args.control_bg is not None:
        with np.load(args.control_bg) as bg:
            dc = float(bg["dc"])
            x = np.asarray(bg["x"], dtype=float)
            om = float(bg["Om"])
            h = float(bg["h"])
        rep["control_bg"] = {
            "dc": dc, "x_min": float(x.min()), "x_max": float(x.max()),
            "Om": om, "h": h,
            "dc_zero": dc == 0.0,
            "x_negative": bool(np.all(x < 0.0)),
            "finite": bool(np.all(np.isfinite(x))),
        }

    for name in ("TT", "EE"):
        if np.any(fam[name] <= 0.0) or np.any(ctl[name] <= 0.0):
            raise SystemExit(f"{name}: non-positive C_l, alpha undefined")
        a, rms = alpha_from_residual(ls, fam[name], ctl[name],
                                     FIT_RANGE[0], FIT_RANGE[1], 4)
        local = [
            {"window": list(w),
             "alpha_pct": 100.0 * alpha_from_residual(
                 ls, fam[name], ctl[name], w[0], w[1], 2)[0]}
            for w in LOCAL_WINDOWS
        ]
        rep[name] = {"alpha_pct": 100.0 * a, "residual_rms": rms,
                     "local": local}
    rep["TE"] = {"note": "sign-changing; alpha not estimated"}

    rep["TT"]["peaks"] = []
    for w in PEAK_WINDOWS:
        pf = peak_position(ls, d_l(ls, fam["TT"]), *w)
        pc = peak_position(ls, d_l(ls, ctl["TT"]), *w)
        rep["TT"]["peaks"].append({
            "window": list(w), "family": pf, "control": pc,
            "shift_pct": None if pf is None or pc is None
            else 100.0 * (pf / pc - 1.0),
        })

    rep["TE"]["zeros"] = []
    for w in TE_ZERO_WINDOWS:
        zf = zero_position(ls, fam["TE"], *w)
        zc = zero_position(ls, ctl["TE"], *w)
        rep["TE"]["zeros"].append({
            "window": list(w), "family": zf, "control": zc,
            "shift_pct": None if zf is None or zc is None
            else 100.0 * (zf / zc - 1.0),
        })

    alpha_tt = rep["TT"]["alpha_pct"] / 100.0
    ctl_shift = resample(ls, ctl["TT"], alpha_tt)
    rep["TT"]["bins_after_shift"] = [
        ratio_stats(ls, fam["TT"], ctl_shift, *b) for b in BINS]
    raw_ratio = fam["TT"] / ctl["TT"]
    rep["TT"]["low_l"] = {
        str(int(l)): 100.0 * (float(np.interp(l, ls, raw_ratio)) - 1.0)
        for l in (2, 4, 8, 15, 30)
    }
    m = (ls >= 1201) & (ls <= 1500)
    r = fam["TT"][m] / ctl_shift[m]
    coef = np.polyfit(ls[m], r, 1)
    resid = r - np.polyval(coef, ls[m])
    rep["TT"]["high_l"] = {
        "slope_per_l": float(coef[0]),
        "median_pct": 100.0 * float(np.median(r) - 1.0),
        "peak_to_peak_pct": 100.0 * float(resid.max() - resid.min()),
    }

    rep["P2"] = {
        "alpha_pct": rep["TT"]["alpha_pct"],
        "target_pct": 100.0 * P2_ALPHA,
        "residual_pct": 100.0 * (rep["TT"]["alpha_pct"] / 100.0 - P2_ALPHA),
        "pass": abs(rep["TT"]["alpha_pct"] / 100.0 - P2_ALPHA) <= P2_TOL,
    }
    bins_pct = [b["median_pct"] / 100.0 for b in rep["TT"]["bins_after_shift"]]
    t1 = [rep["TT"]["peaks"][0]["shift_pct"],
          rep["TT"]["peaks"][2]["shift_pct"]]
    t1 += [z["shift_pct"] for z in rep["TE"]["zeros"][:3]]
    t1 = [x for x in t1 if x is not None]
    all_shifts = [p["shift_pct"] for p in rep["TT"]["peaks"]
                  if p["shift_pct"] is not None]
    all_shifts += [z["shift_pct"] for z in rep["TE"]["zeros"]
                   if z["shift_pct"] is not None]
    rep["T1"] = {
        "shifts_pct": t1,
        "spread_pct": None if not t1 else max(t1) - min(t1),
        "pass": bool(t1) and (max(t1) - min(t1)) <= 0.05,
        "all_shifts_pct": all_shifts,
        "all_spread_pct": None if not all_shifts
        else max(all_shifts) - min(all_shifts),
    }
    m5 = (ls >= 2) & (ls <= 30)
    l5 = ls[m5]
    r5 = savgol_filter(raw_ratio[m5], 7, 2)
    i5 = int(np.argmin(r5))
    zc = None
    for i in range(len(l5) - 1):
        if (r5[i] - 1.0) * (r5[i + 1] - 1.0) < 0.0:
            zc = float(l5[i] + (1.0 - r5[i]) * (l5[i + 1] - l5[i])
                       / (r5[i + 1] - r5[i]))
            break
    pos = float(np.median(raw_ratio[(ls >= 2) & (ls <= 5)]))
    neg = float(np.median(raw_ratio[(ls >= 15) & (ls <= 30)]))
    t5_pass = (pos > 1.0 and neg < 1.0 and zc is not None
               and 5.0 <= float(l5[i5]) <= 12.0
               and abs(float(r5[i5]) - 1.0) <= 0.005)
    rep["T5"] = {
        "median_pct_2_5": 100.0 * (pos - 1.0),
        "median_pct_15_30": 100.0 * (neg - 1.0),
        "min_l": float(l5[i5]),
        "min_pct": 100.0 * (float(r5[i5]) - 1.0),
        "zero_crossing_l": zc,
        "pass": bool(t5_pass),
        "note": "raw ratio; geometric alpha kept",
    }
    rep["T4"] = {
        "signs": [bool(v > 0.0) for v in bins_pct],
        "pass_sign": all(v > 0.0 for v in bins_pct),
        "in_amplitude": all(T4_LO <= abs(v) <= T4_HI for v in bins_pct),
    }
    rep["TE"]["bins_after_shift"] = []
    for b in BINS:
        rb = ratio_stats(ls, fam["TE"], resample_signed(ls, ctl["TE"], alpha_tt), *b)
        mc = (ls >= b[0]) & (ls <= b[1])
        med_c = float(np.median(ctl["TE"][mc]))
        rb["control_sign"] = 0 if med_c == 0.0 else int(np.sign(med_c))
        rb["same_sign"] = bool(np.sign(rb["median_ratio"] - 1.0)
                               == np.sign(med_c))
        rep["TE"]["bins_after_shift"].append(rb)
    rep["T6"] = {
        "peak_to_peak_pct": rep["TT"]["high_l"]["peak_to_peak_pct"],
        "pass": rep["TT"]["high_l"]["peak_to_peak_pct"] <= 100.0 * T6_MAX_P2P,
    }

    print(json.dumps(rep, indent=2, ensure_ascii=False))
    if args.json is not None:
        args.json.write_text(json.dumps(rep, indent=2, ensure_ascii=False),
                             encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
