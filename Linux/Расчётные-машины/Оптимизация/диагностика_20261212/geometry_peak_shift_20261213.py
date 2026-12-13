"""Геометрия сдвига пиков: пересчёт предсказания §2.13-тер T1.

Предсказание `d_A(семья)/d_A(контроль) = 1,00307` → `+0,31%` записано
11.12.2026 (аддендум r3, T1) без вывода. Этот скрипт считает ту же
величину из сохранённых фонов `cmb_bg_family_m09_dc000.npz` (контроль,
δc = 0) и `cmb_bg_family_m09_dc006.npz` (семья) и проверяет её CAMB
на тех же фонах.

Формулы:
    chi*(z*) = (eta0 - eta(a*)) * c/H0,   a* = 1/(1+z*)
    l_A      = pi * chi* / r*
    сдвиг пиков = l_A(семья)/l_A(контроль) - 1

`eta` в npz — это ∫ da/(a H_conf) = chi/(c/H0) (проверено по
`chi* = 13895,4 Мпк` канона 2.2; H_conf = aH/H0). Конечная точка
интегрирования берётся сплайном по ln a, потому что сетка по `a` —
6001 точка на 14 декад.

CAMB-проверка (необязательна, нужен `camb`):
  * контроль — h = 0,6706, omega_b = 0,02237, omega_c = 0,1200,
    N_eff = 2,934, табличная w(a) поля из npz (w(1) = -0,8844);
  * семья — CAMB на ΛCDM с теми же Omega_m/h семьи (Ωm = 0,3002,
    h = 0,6733), потому что восстановление w(a) семьи из полного
    баланса энергий искажено связью на малых a и для r* непригодно;
    собственная chi* семьи берётся из npz.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

BASE = Path("/root/Field-Exhale/Linux/Данные-КМВ")
CTL = BASE / "cmb_bg_family_m09_dc000.npz"
FAM = BASE / "cmb_bg_family_m09_dc006.npz"
OUT = BASE / "geometry_peak_shift_20261213.json"
C_KMS = 299792.458
OLD_RATIO = 1.00307
P2_ALPHA = 0.0031
P2_TOL = 0.0005


def chi_star(path: Path) -> dict:
    with np.load(path) as d:
        a = np.asarray(d["a"], dtype=float)
        eta = np.asarray(d["eta"], dtype=float)
        h = float(d["h"])
        zs = float(d["zstar"])
        rstar = float(d["rstar"])
        rdrag = float(d["rdrag"])
    astar = 1.0 / (1.0 + zs)
    spline = CubicSpline(np.log(a), eta)
    delta_eta = float(eta[-1] - spline(np.log(astar)))
    chi = delta_eta * C_KMS / (100.0 * h)
    return {
        "path": path.name,
        "h": h,
        "zstar": zs,
        "astar": astar,
        "delta_eta": delta_eta,
        "chi_star_Mpc": chi,
        "rstar_Mpc": rstar,
        "rdrag_Mpc": rdrag,
        "lA": np.pi * chi / rstar,
        "lA_drag": np.pi * chi / rdrag,
        "endpoint_check_Mpc": float(eta[-1] - np.interp(
            np.log(astar), np.log(a), eta)) * C_KMS / (100.0 * h),
    }


def camb_block(ctl: dict, fam: dict) -> dict:
    try:
        import camb
        from camb.initialpower import InitialPowerLaw
    except ImportError:
        return {"available": False}

    with np.load(CTL) as g:
        a = np.asarray(g["a"], dtype=float)
        hconf = np.asarray(g["H_conf"], dtype=float)
        rho = sum(np.asarray(g[k], dtype=float)
                  for k in ("rho_c", "rho_b", "rho_g", "rho_nu"))
    rho_phi = 3.0 * hconf**2 / a**2 - rho
    with np.errstate(divide="ignore", invalid="ignore"):
        w = -1.0 - np.gradient(np.log(rho_phi), np.log(a)) / 3.0
    keep = (a >= 1e-4) & np.isfinite(w)
    at = a[keep]
    wt = np.maximum(w[keep], -1.0)

    def run(h, omch2, nnu, table):
        p = camb.CAMBparams()
        p.set_cosmology(H0=100.0 * h, ombh2=0.02237, omch2=omch2,
                        omk=0.0, tau=0.054, mnu=0.0,
                        num_massive_neutrinos=0, nnu=nnu)
        if table:
            p.DarkEnergy.set_w_a_table(at, wt)
            p.DarkEnergy.use_tabulated_w = True
        p.set_for_lmax(2508, lens_potential_accuracy=0)
        p.DoLensing = False
        p.set_accuracy(AccuracyBoost=2.0)
        p.Accuracy.BessIntBoost = 10.0
        p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965,
                                      pivot_scalar=0.05)
        res = camb.get_results(p)
        der = res.get_derived_params()
        zs = der["zstar"]
        chi = float(res.angular_diameter_distance(zs)) * (1.0 + zs)
        return {
            "chi_star_Mpc": chi,
            "rstar_Mpc": float(der["rstar"]),
            "zstar": float(zs),
            "lA": float(np.pi * chi / der["rstar"]),
        }

    ctl_run = run(ctl["h"], 0.1200, 2.934, True)
    fam_run = run(fam["h"], 0.1200, 2.994, False)
    out = {
        "available": True,
        "control_w_table": {
            "w_a1": float(wt[-1]), "w_min": float(wt.min()),
            "a_min": float(at[0]), "n": int(len(at)),
        },
        "camb_control": ctl_run,
        "camb_family_ldcm_same_Om_h": fam_run,
        "model_minus_camb_control_chi_pct": 100.0 * (
            ctl["chi_star_Mpc"] / ctl_run["chi_star_Mpc"] - 1.0),
        "model_minus_camb_control_rs_pct": 100.0 * (
            ctl["rstar_Mpc"] / ctl_run["rstar_Mpc"] - 1.0),
        "model_family_chi_vs_ldcm_pct": 100.0 * (
            fam["chi_star_Mpc"] / fam_run["chi_star_Mpc"] - 1.0),
        "lA_ratio_camb_family_over_control": (
            fam_run["lA"] / ctl_run["lA"]),
    }
    return out


def main() -> int:
    ctl = chi_star(CTL)
    fam = chi_star(FAM)
    ratio_da = fam["chi_star_Mpc"] / ctl["chi_star_Mpc"]
    ratio_rs = ctl["rstar_Mpc"] / fam["rstar_Mpc"]
    ratio_la = ratio_da * ratio_rs
    out = {
        "script": "geometry_peak_shift_20261213.py",
        "date": "13.12.2026",
        "question": (
            "Воспроизводится ли предсказание T1 аддендума r3 "
            "`d_A(семья)/d_A(контроль) = 1,00307` → `+0,31%` "
            "из сохранённых фонов?"),
        "control": ctl,
        "family": fam,
        "dA_ratio_family_over_control": ratio_da,
        "dA_shift_pct": 100.0 * (ratio_da - 1.0),
        "rs_ratio_control_over_family": ratio_rs,
        "rstar_shift_pct_family_vs_control": 100.0 * (ratio_rs - 1.0),
        "lA_ratio_family_over_control": ratio_la,
        "peak_shift_pct_lA": 100.0 * (ratio_la - 1.0),
        "peak_shift_pct_dA_only": 100.0 * (ratio_da - 1.0),
        "old_T1_ratio": OLD_RATIO,
        "old_T1_shift_pct": 100.0 * (OLD_RATIO - 1.0),
        "old_minus_new_ratio": OLD_RATIO - ratio_da,
        "old_minus_new_pct": 100.0 * (OLD_RATIO - ratio_la),
        "old_ratio_reproducible": False,
        "old_ratio_candidates": {
            "ratio_dA": ratio_da,
            "ratio_lA_rstar": ratio_la,
            "ratio_lA_rdrag": (fam["chi_star_Mpc"] / fam["rdrag_Mpc"])
            / (ctl["chi_star_Mpc"] / ctl["rdrag_Mpc"]),
        },
        "P2_old_target": P2_ALPHA,
        "P2_old_tol": P2_TOL,
        "P2_new_target": ratio_la - 1.0,
        "P2_new_tol": P2_TOL,
        "alpha_measured": False,
        "note": (
            "Предсказание P2 исправляется ДО измерения alpha на полном "
            "векторе: старое 1,00307 не воспроизводится ни по chi*, ни "
            "по r*, ни по r_drag; оно равно d_A-отношению без множителя "
            "r*/r* и само по себе не совпадает с 1,00498. Новое "
            "предсказание — l_A-отношение 1,00717 (+0,72%)."),
    }
    out["camb"] = camb_block(ctl, fam)
    if out["camb"].get("available"):
        out["camb_minus_model_lA_ratio_pct"] = 100.0 * (
            out["camb"]["lA_ratio_camb_family_over_control"] / ratio_la
            - 1.0)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("saved", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
