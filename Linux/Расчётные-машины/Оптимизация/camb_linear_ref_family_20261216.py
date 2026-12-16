"""Линейный эталон CAMB на физическом семейном фоне (P1 пререгистрации 2.15).

Пререгистрация 2.15 (`prereg_lensed_chi2_20261215.md`, §2, P1):
  * наш `C_L^phiphi` из `PH` (merge-продукт);
  * эталон — линейный CAMB без halofit (`NonLinear_none`) на том же
    физическом семейном фоне `cmb_bg_family_m09_dc006_ai1e8.npz`
    (h = 0.6733, Ωm = 0.3002, табличная w(a), N_eff = 2.994), как
    `_camb_params` в `cmb11b_cl.py` для merge-продукта:
    `omch2 = Oc*h^2*(1+eps)`, `nnu = neff`, `lmax = 2508`.
  * CAMB 2.0.5: `NonLinear_none`, `DoLensing=True` (в CAMB 2.0.5
    `get_lens_potential_cls` без `DoLensing` возвращает нули),
    `lens_potential_accuracy=2`, `AccuracyBoost=2.0`, `BessIntBoost=10.0`,
    `limber_phi_lmin=1e6` (сверка: `limber_phi_lmin=100` даёт то же бит в бит).

Файл — отдельный; старые эталоны не перезаписываются. Проверяется, что
`NonLinear == NonLinear_none`, `max_l == 2708`, `max_eta_k == 36000`,
и что CAMB на этом фоне воспроизводит `z*`, `r*`, `rdrag` фона.

Запуск:
  python3 camb_linear_ref_family_20261216.py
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
LINUX = HERE.parents[1]
DATA = LINUX / "Данные-КМВ"
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import cmb11b as M  # noqa: E402
import cmb11b_cl as C  # noqa: E402

BG_PATH = DATA / "cmb_bg_family_m09_dc006_ai1e8.npz"
PREREG = LINUX / "Отчёты-расчётов/prereg_lensed_chi2_20261215.md"
OUT_NPZ = DATA / "camb_linear_ref_family_l2508_20261216.npz"
OUT_JSON = DATA / "camb_linear_ref_family_l2508_20261216.json"
LMAX = 2508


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


def main() -> int:
    t0 = time.time()
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    bg = M.Bg(str(BG_PATH))
    M.set_h0(M.bg_h(bg))
    p = C._camb_params(bg, LMAX, lensing=True)
    from camb import model
    if p.NonLinear != model.NonLinear_none:
        raise RuntimeError(f"P1 reference must be linear, got {p.NonLinear}")
    p.SourceTerms.limber_phi_lmin = 10 ** 6
    if int(p.max_l) != 2708 or float(p.max_eta_k) != 36000.0:
        raise RuntimeError(f"unexpected internal grid: max_l={p.max_l} "
                           f"max_eta_k={p.max_eta_k}")
    if not p.DoLensing:
        raise RuntimeError("DoLensing must be True for lens potential")

    import camb
    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(lmax=LMAX, CMB_unit="muK", raw_cl=True)
    lens = res.get_lensed_scalar_cls(lmax=LMAX, CMB_unit="muK", raw_cl=True)
    pp = res.get_lens_potential_cls(lmax=LMAX, raw_cl=True)[:, 0]
    if unl.shape[0] < LMAX + 1 or lens.shape[0] < LMAX + 1 or len(pp) < LMAX + 1:
        raise RuntimeError("CAMB returned too few multipoles")

    d = res.get_derived_params()
    zs = float(d["zstar"])
    chi = float(res.angular_diameter_distance(zs)) * (1.0 + zs)
    derived = {
        "zstar": zs,
        "rstar": float(d["rstar"]),
        "rdrag": float(d["rdrag"]),
        "chi_star_Mpc": chi,
    }
    bgd = {"zstar": bg.zstar, "rstar": bg.rstar, "rdrag": bg.rdrag}
    rel_der = {k: derived[k] / bgd[k] - 1.0 for k in ("zstar", "rstar", "rdrag")}
    for key, val in rel_der.items():
        if abs(val) > 1e-4:
            raise RuntimeError(f"CAMB background differs from bg in {key}: {val:.3e}")

    h = float(M.bg_h(bg))
    ombh2 = float(bg.Ob) * h * h
    omch2_raw = float(bg.Oc) * h * h
    omch2 = omch2_raw * (1.0 + float(bg.eps))
    params = {
        "script": "camb_linear_ref_family_20261216.py",
        "camb_version": camb.__version__,
        "background": BG_PATH.name,
        "bg_sha256": sha256_file(BG_PATH),
        "bg_md5": md5_file(BG_PATH),
        "h": h,
        "Om": float(bg.Om) if hasattr(bg, "Om") else None,
        "Ob": float(bg.Ob),
        "Oc": float(bg.Oc),
        "eps": float(bg.eps),
        "ombh2": ombh2,
        "omch2_raw_Oc_h2": omch2_raw,
        "omch2": omch2,
        "nnu": float(bg.neff),
        "tau": 0.054,
        "mnu": 0.0,
        "num_massive_neutrinos": 0,
        "As": C.A_S,
        "ns": C.NS,
        "pivot_scalar": C.K0,
        "lmax": LMAX,
        "AccuracyBoost": 2.0,
        "BessIntBoost": 10.0,
        "label": "GR_linear_family_bg",
        "DoLensing": True,
        "lens_potential_accuracy": 2,
        "non_linear": "NonLinear_none",
        "max_l_internal": int(p.max_l),
        "max_eta_k_internal": float(p.max_eta_k),
        "limber_phi_lmin": int(p.SourceTerms.limber_phi_lmin),
        "derived_params": derived,
        "prereg": "prereg_lensed_chi2_20261215.md §2 P1",
        "prereg_sha256": sha256_file(PREREG),
    }
    params_json = json.dumps(params, sort_keys=True, ensure_ascii=False)
    params_sha = hashlib.sha256(params_json.encode()).hexdigest()

    arrays = {
        "Cl_camb_PP_linear_family": np.asarray(pp[:LMAX + 1], float),
        "Cl_camb_TT_uK2_linear_family": np.asarray(unl[:LMAX + 1, 0], float),
        "Cl_camb_EE_uK2_linear_family": np.asarray(unl[:LMAX + 1, 1], float),
        "Cl_camb_TE_uK2_linear_family": np.asarray(unl[:LMAX + 1, 3], float),
        "Cl_camb_TT_lens_uK2_linear_family": np.asarray(lens[:LMAX + 1, 0], float),
        "Cl_camb_EE_lens_uK2_linear_family": np.asarray(lens[:LMAX + 1, 1], float),
        "Cl_camb_TE_lens_uK2_linear_family": np.asarray(lens[:LMAX + 1, 3], float),
        "ls": np.arange(LMAX + 1, dtype=np.int32),
        "params_json": np.array(params_json),
        "params_sha256": np.array(params_sha),
        "note": np.array(
            "Линейный CAMB (NonLinear_none) на физическом семейном фоне "
            "cmb_bg_family_m09_dc006_ai1e8 (h=0.6733, Ωm=0.3002, "
            "omch2=Oc*h^2*(1+eps), nnu=2.994) для P1 пререгистрации 2.15; "
            "lmax=2508, DoLensing=True нужен только для C_L^phiphi и "
            "линзенных массивов. Отдельный файл; старые эталоны не "
            "перезаписаны."),
    }
    tmp = OUT_NPZ.with_name(OUT_NPZ.name + ".tmp")
    with tmp.open("wb") as stream:
        np.savez_compressed(stream, **arrays)
        stream.flush()
    tmp.replace(OUT_NPZ)
    npz_info = {
        "path": str(OUT_NPZ.relative_to(LINUX.parent)),
        "size": OUT_NPZ.stat().st_size,
        "sha256": sha256_file(OUT_NPZ),
        "md5": md5_file(OUT_NPZ),
    }
    out = {
        "status": "linear CAMB reference on family physical background for prereg 2.15 P1; frozen before opening family 2708+tail",
        "date": "16.12.2026",
        "started_utc": started,
        "finished_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "elapsed_sec": time.time() - t0,
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "prereg_sha256": sha256_file(PREREG),
        "params": params,
        "params_sha256": params_sha,
        "file": npz_info,
        "background_check": {
            "bg_derived": bgd,
            "camb_derived": derived,
            "rel_camb_minus_bg": rel_der,
        },
        "checks": {
            "NonLinear": str(p.NonLinear),
            "DoLensing": bool(p.DoLensing),
            "max_l": int(p.max_l),
            "max_eta_k": float(p.max_eta_k),
            "lens_output_margin": int(p.lens_output_margin),
            "limber_phi_lmin": int(p.SourceTerms.limber_phi_lmin),
        },
        "note": (
            "Опорный C_L^phiphi P1 на том же физическом фоне семьи, что "
            "и наш конвейер. Сверяется с полем Cl_camb_PP merge-продукта "
            "семьи. Числа семьи не открывались."),
    }
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({
        "elapsed_sec": out["elapsed_sec"],
        "checks": out["checks"],
        "derived": derived,
        "rel_der": rel_der,
        "file": npz_info,
        "json": str(OUT_JSON.relative_to(LINUX.parent)),
    }, indent=1, ensure_ascii=False))
    print("saved", OUT_JSON, OUT_NPZ)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
