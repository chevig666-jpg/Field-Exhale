"""Линейный CAMB-эталон dc=0 с повышенной точностью (20.12.2026): диагностический вариант для f_b.

Тот же фон и физика, что camb_linear_ref_dc000_20261217.py, но AccuracyBoost=3.0 и
lens_potential_accuracy=3. Новый отдельный файл; исходный эталон не перезаписывается.


Фон: Linux/Данные-КМВ/cmb_bg_family_m09_dc000_ai1e8.npz
  h = 0.6733, Om = 0.3002, Oc = 0.25085436350901885, eps = 0, dc = 0,
  m_bg = m_pert = 0.9, neff = 2.994.

На dc=0 rho_c = 3*Oc*a^-3 точно (eps=0), а скалярное поле имеет
канонический cs2=1.  Табличная w(a) строится из фоновых полей:
  w = (x^2 - y^2)/(x^2 + y^2),  y^2 = m_bg^2 u^2/(6 E^2),  E = H_conf/a.
CAMB 2.0.5: ombh2=Ob*h^2, omch2=Oc*h^2, nnu=neff, DarkEnergy с
табличной w(a) и cs2=1, limber_phi_lmin=1e6, lmax=2508.

Файл — новый и отдельный; старые эталоны не перезаписываются.
Запуск: python3 camb_linear_ref_dc000_20261217.py
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / "Данные-КМВ"
BG = BASE / "cmb_bg_family_m09_dc000_ai1e8.npz"
OUT_NPZ = BASE / "camb_linear_ref_dc000_l2508_boost3_20261220.npz"
OUT_JSON = BASE / "camb_linear_ref_dc000_l2508_boost3_20261220.json"
LMAX = 2508


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    started = datetime.now(timezone.utc)
    t0 = time.time()
    import camb
    from camb.initialpower import InitialPowerLaw

    g = np.load(BG, allow_pickle=True)
    a = np.asarray(g["a"], float)
    Hc = np.asarray(g["H_conf"], float)
    h = float(g["h"])
    ob = float(g["Ob"])
    oc = float(g["Oc"])
    og = float(g["Og"])
    onu = float(g["Onu"])
    nnu = float(g["neff"])
    eps = float(g["eps"]) if "eps" in g.files else 0.0
    dc = float(g["dc"]) if "dc" in g.files else 0.0
    m_bg = float(g["m_bg"])
    x = np.asarray(g["x"], float)
    u = np.asarray(g["u"], float)
    assert abs(eps) < 1e-15 and abs(dc) < 1e-15, (eps, dc)
    rc = np.asarray(g["rho_c"], float)
    ratio = rc / (3.0 * oc * a**-3)
    assert np.max(np.abs(ratio - 1.0)) < 1e-8, (
        float(np.min(ratio)), float(np.max(ratio)))

    E2 = (Hc / a) ** 2
    y2 = m_bg * m_bg * u * u / (6.0 * E2)
    w = (x * x - y2) / (x * x + y2)
    keep = (a >= 1e-4) & np.isfinite(w)
    at = np.ascontiguousarray(a[keep])
    wt = np.ascontiguousarray(w[keep])

    p = camb.CAMBparams()
    p.set_cosmology(H0=100.0 * h, ombh2=ob * h * h, omch2=oc * h * h,
                    omk=0.0, tau=0.054, mnu=0.0,
                    num_massive_neutrinos=0, nnu=nnu)
    p.DarkEnergy.set_w_a_table(at, wt)
    p.DarkEnergy.use_tabulated_w = True
    p.DarkEnergy.cs2 = 1.0
    p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    p.set_accuracy(AccuracyBoost=3.0)
    p.Accuracy.BessIntBoost = 10.0
    p.set_for_lmax(LMAX, lens_potential_accuracy=3, nonlinear=False)
    p.DoLensing = True
    p.SourceTerms.limber_phi_lmin = 10**6

    from camb import model
    if p.NonLinear != model.NonLinear_none:
        raise RuntimeError(f"reference must be linear: {p.NonLinear}")
    if not p.DoLensing:
        raise RuntimeError("DoLensing must be True for lev potential")
    params = {
        "script": Path(__file__).name,
        "script_sha256": sha256_file(Path(__file__)),
        "camb_version": camb.__version__,
        "background": BG.name,
        "bg_sha256": sha256_file(BG),
        "h": h, "Ob": ob, "Oc": oc, "Og": og, "Onu": onu,
        "ombh2": ob * h * h, "omch2": oc * h * h,
        "nnu": nnu, "tau": 0.054, "mnu": 0.0,
        "num_massive_neutrinos": 0,
        "As": 2.1e-9, "ns": 0.965, "pivot_scalar": 0.05,
        "lmax": LMAX,
        "cs2": 1.0,
        "tabulated_w": True,
        "w_table_source": "w=(x^2-y^2)/(x^2+y^2), "
                          "y^2=m_bg^2*u^2/(6*E^2), a>=1e-4",
        "w_table_n": int(len(at)),
        "w_table_a_min": float(at[0]),
        "w_table_a_max": float(at[-1]),
        "AccuracyBoost": 3.0,
        "BessIntBoost": 10.0,
        "DoLensing": True,
        "lens_potential_accuracy": 3,
        "non_linear": "NonLinear_none",
        "max_l_internal": int(p.max_l),
        "max_eta_k_internal": float(p.max_eta_k),
        "limber_phi_lmin": int(p.SourceTerms.limber_phi_lmin),
    }
    params_json = json.dumps(params, sort_keys=True, ensure_ascii=False)
    params_sha = hashlib.sha256(params_json.encode()).hexdigest()

    res = camb.get_results(p)
    derived = res.get_derived_params()
    zs = float(derived["zstar"])
    chi_star = float(res.angular_diameter_distance(zs)) * (1.0 + zs)
    H_camb = np.asarray(res.h_of_z([0.0, 0.5, 1.0, 5.0, 100.0, 500.0, 1000.0]),
                        float)
    H0_MPC = 100.0 * h / 299792.458
    H_rel = []
    for zz, Hc_ in zip([0.0, 0.5, 1.0, 5.0, 100.0, 500.0, 1000.0], H_camb):
        aa = 1.0 / (1.0 + zz)
        E_st = float(np.interp(aa, a, Hc / a))
        H_rel.append(Hc_ / H0_MPC / E_st - 1.0)

    pp = np.asarray(res.get_lens_potential_cls(lmax=LMAX, raw_cl=True)[:, 0],
                    float)
    unl = np.asarray(res.get_unlensed_scalar_cls(lmax=LMAX, CMB_unit="muK",
                                                 raw_cl=True), float)
    lens = np.asarray(res.get_lensed_scalar_cls(lmax=LMAX, CMB_unit="muK",
                                                raw_cl=True), float)
    ls = np.arange(0, LMAX + 1, dtype=int)
    elapsed = time.time() - t0

    note = ("CAMB 2.0.5 linear (NonLinear_none), DoLensing=True, "
            "lmax=2508, CS2=1, tabulated w(a) from family dc000 x,u "
            "fields, nnu=neff=2.994, limber_phi_lmin=1e6, "
            "diagnostic precision variant AccuracyBoost=3.0, lens_potential_accuracy=3")
    np.savez(OUT_NPZ,
             Cl_camb_PP_linear_dc000=pp,
             Cl_camb_TT_uK2_linear_dc000=unl[:, 0],
             Cl_camb_EE_uK2_linear_dc000=unl[:, 1],
             Cl_camb_TE_uK2_linear_dc000=unl[:, 3],
             Cl_camb_TT_lens_uK2_linear_dc000=lens[:, 0],
             Cl_camb_EE_lens_uK2_linear_dc000=lens[:, 1],
             Cl_camb_TE_lens_uK2_linear_dc000=lens[:, 3],
             ls=ls, w_a_table=at, w_table=wt,
             params_json=params_json, params_sha256=params_sha,
             bg_sha256=sha256_file(BG), note=note)
    finished = datetime.now(timezone.utc)
    out = {
        "created_utc": finished.isoformat(),
        "started_utc": started.isoformat(),
        "elapsed_sec": elapsed,
        "script": Path(__file__).name,
        "script_sha256": sha256_file(Path(__file__)),
        "background": str(BG),
        "background_sha256": sha256_file(BG),
        "npz": str(OUT_NPZ),
        "npz_size": OUT_NPZ.stat().st_size,
        "npz_sha256": sha256_file(OUT_NPZ),
        "npz_md5": md5_file(OUT_NPZ),
        "params_sha256": params_sha,
        "lmax": LMAX,
        "nnu": nnu,
        "h": h, "Ob": ob, "Oc": oc, "Og": og, "Onu": onu,
        "cs2": 1.0,
        "w_table_n": int(len(at)),
        "w_table_a_min": float(at[0]), "w_table_a_max": float(at[-1]),
        "w_table_min": float(wt.min()), "w_table_max": float(wt.max()),
        "w_table_at_a1": float(wt[-1]),
        "rho_c_ratio_min": float(ratio.min()),
        "rho_c_ratio_max": float(ratio.max()),
        "derived": {"zstar": zs,
                    "rstar": float(derived["rstar"]),
                    "rdrag": float(derived["rdrag"]),
                    "chi_star_Mpc": chi_star},
        "background_derived": {"zstar": float(g["zstar"]),
                               "rstar": float(g["rstar"]),
                               "rdrag": float(g["rdrag"])},
        "H_rel_at_z_0_0.5_1_5_100_500_1000": H_rel,
        "pp_L_2_10_100_500_1000_2000_2500": [
            float(pp[L]) for L in (2, 10, 100, 500, 1000, 2000, 2500)],
        "note": note,
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: out[k] for k in (
        "created_utc", "npz_size", "npz_sha256", "npz_md5",
        "params_sha256", "w_table_min", "w_table_max", "w_table_at_a1",
        "derived", "pp_L_2_10_100_500_1000_2000_2500")},
        ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
