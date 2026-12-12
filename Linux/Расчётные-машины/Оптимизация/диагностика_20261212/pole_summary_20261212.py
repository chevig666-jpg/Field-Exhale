#!/usr/bin/env python3
"""Сводка трасс полюса: таблица для §7 канона 2.2 (12.12.2026).

Читает npz-файлы pole_trace_Radau_idx*.npz, считает k/H0, расстояние
до lambda=1 в точке минимального |denom|, числитель A = -Phi*denom/a^2
и точку фонового пересечения f(a)=k^2.  Ничего не пишет в канон.
"""
from __future__ import annotations

import glob
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

RUN = Path(__file__).resolve().parents[4]
DATA = RUN / "Linux" / "Данные-КМВ"
BG = DATA / "cmb_bg_family_m09_dc006_ai1e8.npz"
GRID = RUN / "Linux" / "Расчётные-машины" / "Оптимизация" / (
    "grid_step1_khybrid_lowk_k03_2267.npy")


def background_crossings():
    d = np.load(BG)
    a = np.asarray(d["a"], float)
    Hc = np.asarray(d["H_conf"], float)
    x = np.asarray(d["x"], float)
    o = np.argsort(a)
    a, Hc, x = a[o], Hc[o], x[o]
    f = 3.0 * (Hc * x) ** 2
    spline = CubicSpline(np.log(a), f)
    return a, f, spline


def crossing_a(spline, k2, a):
    if spline(np.log(a[0])) <= k2:
        return np.nan
    aa = np.exp(np.linspace(np.log(a[0]), np.log(a[-1]), 400000))
    ff = spline(np.log(aa))
    hit = ff <= k2
    if not hit.any():
        return np.nan
    return float(aa[np.argmax(hit)])


def get(d, name, default=np.nan):
    if name in d.files:
        v = d[name]
        if np.ndim(v) == 0:
            if isinstance(v.item(), str):
                return str(v.item())
            return float(v)
        return v
    return default


def main():
    grid = np.load(GRID)
    a, f, spline = background_crossings()
        # k/H0: H0 из фона family (h = 0.6733); в трассе k_mpc уже в Mpc^-1.
    h0 = 2.2458870529691577e-04
    rows = []
    for path in sorted(glob.glob(str(DATA / "pole_trace_Radau_idx*.npz"))):
        d = np.load(path)
        idx = int(get(d, "index"))
        k_mpc = float(get(d, "k_mpc"))
        k_h0 = k_mpc / h0
        two_k2 = 2.0 * k_h0 * k_h0
        den = float(get(d, "min_abs_denom"))
        a_min = float(get(d, "a_at_min"))
        lam_min = get(d, "min_lam", np.nan)
        a_lam = get(d, "a_at_min_lam", np.nan)
        phi = get(d, "phi_at_min", np.nan)
        one_minus_lam = den / two_k2 if two_k2 else np.nan
        # A = -Phi*denom/a^2; в точке минимума |denom| lambda > 1,
        # поэтому denom < 0 и A = Phi*|denom|/a^2.  Считаем только
        # в окрестности полюса; у строк без пересечения число не имеет смысла.
        near = np.isfinite(phi) and one_minus_lam < 1e-6
        amp = phi * den / (a_min * a_min) if near else np.nan
        rows.append({
            "index": idx,
            "k_mpc": k_mpc,
            "k_h0": k_h0,
            "a_cross": crossing_a(spline, k_h0 * k_h0, a),
            "min_lam": lam_min,
            "lambda_min_minus_1": (lam_min - 1.0
                                   if np.isfinite(lam_min) else np.nan),
            "a_at_min_lam": a_lam,
            "min_abs_denom": den,
            "one_minus_lam": one_minus_lam,
            "a_at_min": a_min,
            "phi_at_min": phi,
            "A_at_min": amp,
            "status": str(get(d, "status", "")),
            "error": str(get(d, "error", "")),
        })
    rows.sort(key=lambda r: r["index"])
    print("| idx | k/H0 | a*(f=k^2) | min lambda | lambda_min-1 | "
          "min|denom| | |1-lambda| | a(min denom) | Phi | A | status |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---|")
    for r in rows:
        amp = "—" if not np.isfinite(r["A_at_min"]) else f"{r['A_at_min']:.4f}"
        phi = ("—" if (not np.isfinite(r["phi_at_min"])
                      or not np.isfinite(r["a_cross"]))
               else f"{r['phi_at_min']:.4e}")
        print("| {index} | {k_h0:.6f} | {a_cross:.4e} | {min_lam:.9f} | "
              "{lm1:.2e} | {min_abs_denom:.3e} | "
              "{one_minus_lam:.3e} | {a_at_min:.4e} | "
              "{phi} | {amp} | {status} |".format(
                  lm1=r["lambda_min_minus_1"], phi=phi, amp=amp, **r))
    out = DATA / "pole_trace_summary_20261212.json"
    out.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
    print(f"\njson: {out}")


if __name__ == "__main__":
    main()
