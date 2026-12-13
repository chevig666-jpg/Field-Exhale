"""Измерение предрегистрированного сдвига пиков alpha на полном векторе.

Контроль — CAMB на фоне `cmb_bg_family_m09_dc000.npz` (δc = 0,
h = 0,6706, Ωm = 0,3165, табличная w(a) поля, N_eff = 2,934), тот же
эталон, что объявлен в §2.13-тер. Семья — `cmb11b_cl_family_l2508`
(2264 строки, исключены 87–89). Оценщик — ровно тот, что в
`compare_family_control.py` (shift-and-smooth, полином по ln l), пороги
не трогаются.

Что считается:
  * alpha(family, CAMB control) — измерение;
  * alpha(stage1 model, CAMB stage1) — смещение кода (тот же код, другой
    фон), систематика эталона;
  * jackknife по блокам k — численный пол alpha на полной сетке;
  * инжекция известного сдвига — смещение оценщика;
  * положения первых трёх пиков и нулей TE — число в %.

**Исправленный баг (13.12.2026).** Первый прогон дал контроль с `C_l`
в 48 раз выше семьи на `l = 150` и растущим отношением до `2·10⁴` на
`l = 1500`. Причина не физическая: таблица `w(a)` поля обрезалась
ровно в `-1` (`np.maximum(w, -1)`), а жидкая ТЭ CAMB делит на `1 + w`;
на участке с `w = -1` точно возмущения расходятся. С обрезкой в
`-0,999` фон не меняется (`chi* = 13825,06`, `r* = 145,0033` — те же),
а спектр совпадает с ΛCDM-контролем (`C_l(150) = 1,2196` против
`1,2116`, `C_l(220) = 0,7385` в обоих). Точное `-1` в таблице
запрещено; это записывается как баг эталона, а не как сигнал.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

BASE = Path("/root/Field-Exhale/Linux/Данные-КМВ")
FAM = BASE / "cmb11b_cl_family_l2508_20261212.npz"
ST1 = BASE / "cmb11b_cl_stage1_l2508_20261212.npz"
BG_CTL = BASE / "cmb_bg_family_m09_dc000.npz"
OUT = BASE / "peak_shift_alpha_20261213.json"
MODULE = ("/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация/"
          "compare_family_control.py")


def load_module():
    spec = importlib.util.spec_from_file_location("cfc", MODULE)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cfc"] = mod
    spec.loader.exec_module(mod)
    return mod


def camb_control(amin: float = 1e-4, boost: float = 2.0):
    import camb
    from camb.initialpower import InitialPowerLaw
    with np.load(BG_CTL) as g:
        a = np.asarray(g["a"], dtype=float)
        hconf = np.asarray(g["H_conf"], dtype=float)
        rho = sum(np.asarray(g[k], dtype=float)
                  for k in ("rho_c", "rho_b", "rho_g", "rho_nu"))
    rho_phi = 3.0 * hconf**2 / a**2 - rho
    with np.errstate(divide="ignore", invalid="ignore"):
        w = -1.0 - np.gradient(np.log(rho_phi), np.log(a)) / 3.0
    keep = (a >= amin) & np.isfinite(w)
    at = a[keep]
    wt = np.maximum(w[keep], -0.999)
    p = camb.CAMBparams()
    p.set_cosmology(H0=67.06, ombh2=0.02237, omch2=0.1200, omk=0.0,
                    tau=0.054, mnu=0.0, num_massive_neutrinos=0, nnu=2.934)
    p.DarkEnergy.set_w_a_table(at, wt)
    p.DarkEnergy.use_tabulated_w = True
    p.set_for_lmax(2508, lens_potential_accuracy=0)
    p.DoLensing = False
    p.set_accuracy(AccuracyBoost=boost)
    p.Accuracy.BessIntBoost = 10.0
    p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    res = camb.get_results(p)
    cls = res.get_cmb_power_spectra(p, CMB_unit="muK", raw_cl=True)
    raw = cls["unlensed_scalar"]
    sel = slice(2, 2509)
    return raw[sel, 0], raw[sel, 1], raw[sel, 3]


def cl_from_rows(ks, TH, keep, lmax=2508):
    a_s, ns, k0 = 2.1e-9, 0.965, 0.05
    t_uk = 2.7255e6
    base = (ks / k0)[:, None]**(ns - 1.0)
    pref = (16.0 * np.pi / 9.0) * a_s
    kept = np.flatnonzero(keep)
    runs = np.split(kept, np.flatnonzero(np.diff(kept) > 1) + 1)
    if len(kept) == 0:
        raise ValueError("empty k set")
    integ = sum(np.trapezoid(TH[r]**2 * base[r], x=np.log(ks[r]), axis=0)
                for r in runs)
    return pref * integ * t_uk**2


def main() -> int:
    mod = load_module()
    ctl_tt, ctl_ee, ctl_te = camb_control()

    with np.load(FAM) as f:
        ls = np.asarray(f["ls"], dtype=float)
        fam = {"TT": np.asarray(f["Cl_uK2"], dtype=float),
               "EE": np.asarray(f["Cl_EE_uK2"], dtype=float),
               "TE": np.asarray(f["Cl_TE_uK2"], dtype=float)}
        ks = np.asarray(f["ks"], dtype=float)
        TH = np.asarray(f["TH"], dtype=float)
        excluded = [int(x) for x in f["excluded"]]
    with np.load(ST1) as s:
        st1 = {"TT": np.asarray(s["Cl_uK2"], dtype=float),
               "EE": np.asarray(s["Cl_EE_uK2"], dtype=float),
               "TE": np.asarray(s["Cl_TE_uK2"], dtype=float)}
        st1_camb = {"TT": np.asarray(s["Cl_camb_uK2"], dtype=float),
                    "EE": np.asarray(s["Cl_camb_EE_uK2"], dtype=float),
                    "TE": np.asarray(s["Cl_camb_TE_uK2"], dtype=float)}
        st1_lmax = int(s["lmax"])
    if st1_lmax != 2508:
        raise SystemExit(f"stage1 lmax={st1_lmax}, expected 2508")

    out = {
        "script": "peak_shift_alpha_20261213.py",
        "date": "13.12.2026",
        "family": FAM.name,
        "control": "CAMB at cmb_bg_family_m09_dc000 (w(a) table, N_eff=2.934)",
        "excluded_rows": excluded,
        "ls_range": [float(ls[0]), float(ls[-1])],
        "P2_new_target": 0.0071699793753428,
        "P2_old_target": 0.0031,
        "P2_tol": 0.0005,
    }
    out["control_sanity"] = {
        "note": ("контроль CAMB, w обрезана в -0,999; при точном -1 "
                 "жидкая ТЭ расходится — баг, а не сигнал"),
        "Cl_TT_l150": float(ctl_tt[148]),
        "Cl_TT_l220": float(ctl_tt[218]),
        "Cl_TT_l500": float(ctl_tt[498]),
        "family_over_control_l150": float(fam["TT"][148] / ctl_tt[148]),
        "family_over_control_l220": float(fam["TT"][218] / ctl_tt[218]),
        "family_over_control_l500": float(fam["TT"][498] / ctl_tt[498]),
    }

    for tag in ("TT", "EE"):
        a, rms = mod.alpha_from_residual(ls, fam[tag], ctl_tt if tag == "TT"
                                         else ctl_ee,
                                         mod.FIT_RANGE[0], mod.FIT_RANGE[1], 4)
        local = [{"window": list(w),
                  "alpha_pct": 100.0 * mod.alpha_from_residual(
                      ls, fam[tag], ctl_tt if tag == "TT" else ctl_ee,
                      w[0], w[1], 2)[0]}
                 for w in mod.LOCAL_WINDOWS]
        out[tag] = {"alpha_pct": 100.0 * a, "residual_rms": rms,
                    "local": local}
    out["TE"] = {"note": "sign-changing; alpha not estimated"}

    # code bias: the same code at the stage1 background, against CAMB there
    a_bias, rms_bias = mod.alpha_from_residual(ls, st1["TT"], st1_camb["TT"],
                                               mod.FIT_RANGE[0],
                                               mod.FIT_RANGE[1], 4)
    out["code_bias_stage1_TT"] = {"alpha_pct": 100.0 * a_bias,
                                  "residual_rms": rms_bias}

    # jackknife over contiguous k blocks of the family integral
    keep = np.ones(len(ks), dtype=bool)
    keep[excluded] = False
    idx = np.flatnonzero(keep)
    nb = 8
    edges = np.linspace(0, len(idx), nb + 1).astype(int)
    jk = []
    for b in range(nb):
        k2 = keep.copy()
        k2[idx[edges[b]:edges[b + 1]]] = False
        cl = cl_from_rows(ks, TH, k2)
        a_j, _ = mod.alpha_from_residual(ls, cl, fam["TT"],
                                         mod.FIT_RANGE[0], mod.FIT_RANGE[1], 4)
        jk.append(100.0 * a_j)
    jk = np.array(jk)
    out["jackknife_TT"] = {
        "blocks": nb,
        "note": ("выбрасывание 1/8 диапазона k меняет само определение "
                 "C_l (интеграл по k), поэтому разброс здесь — "
                 "чувствительность определения, а не численный пол alpha; "
                 "пол оценивается по степени полинома и вариантам эталона"),
        "alpha_pct_each": jk.tolist(),
        "mean_pct": float(jk.mean()),
        "std_pct": float(jk.std(ddof=1)),
        "std_of_mean_pct": float(jk.std(ddof=1) / np.sqrt(nb)),
    }

    # calibration: shift the CONTROL by a known amount and recover it
    inj = {}
    for s_pct in (-0.717, -0.5, -0.2, 0.0, 0.2, 0.5, 0.717):
        s = s_pct / 100.0
        ctl_s = mod.resample(ls, ctl_tt, s)
        a_i, _ = mod.alpha_from_residual(ls, ctl_s, ctl_tt,
                                         mod.FIT_RANGE[0], mod.FIT_RANGE[1], 4)
        inj[f"{s_pct:+.3f}"] = {"injected_pct": s_pct,
                                "recovered_pct": 100.0 * a_i,
                                "bias_pct": 100.0 * a_i - s_pct}
    out["injected"] = inj

    # etalon variants: table start and accuracy boost
    out["etalon_variants"] = {}
    for amin, boost in ((1e-4, 2.0), (1e-3, 2.0), (1e-4, 3.0)):
        ct = camb_control(amin, boost)[0]
        a_v, _ = mod.alpha_from_residual(ls, fam["TT"], ct,
                                         mod.FIT_RANGE[0], mod.FIT_RANGE[1], 4)
        out["etalon_variants"][f"amin={amin:g},boost={boost:g}"] = {
            "alpha_pct": 100.0 * a_v}

    # peak positions
    peaks = []
    for w in mod.PEAK_WINDOWS:
        pf = mod.peak_position(ls, mod.d_l(ls, fam["TT"]), *w)
        pc = mod.peak_position(ls, mod.d_l(ls, ctl_tt), *w)
        peaks.append({"window": list(w), "family": pf, "control": pc,
                      "shift_pct": None if pf is None or pc is None
                      else 100.0 * (pf / pc - 1.0)})
    out["TT_peaks"] = peaks

    # TE zeros
    zeros = []
    for w in mod.TE_ZERO_WINDOWS:
        zf = mod.zero_position(ls, fam["TE"], *w)
        zc = mod.zero_position(ls, ctl_te, *w)
        zeros.append({"window": list(w), "family": zf, "control": zc,
                      "shift_pct": None if zf is None or zc is None
                      else 100.0 * (zf / zc - 1.0)})
    out["TE_zeros"] = zeros

    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("saved", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
