"""Линейный линзированный CAMB на контрольном фоне (P2 пререгистрации 2.15).

Пререгистрация 2.15 (`prereg_lensed_chi2_20261215.md`, §2, P2):
  * вариант B — наше линейное линзирование (`Cl_*_lens_uK2` merge-продукта);
  * эталон P2 — линзированный линейный CAMB на фоне контроля
    `cmb_bg_family_m09_dc000.npz` (h = 0.6706, Ωm = 0.3165,
    табличная w(a), N_eff = 2.934);
  * тот же фон, что у `χ²(GR,NL)` (`cmb_gr_nl_control_20261216.py`), но
    без halofit и с линейным линзированием: NonLinear_none, DoLensing=True,
    lens_potential_accuracy=2, lmax=2508 (внутренние max_l=2708,
    max_eta_k=36000), AccuracyBoost=2.0, BessIntBoost=10.0.

Таблица w(a) строится из `cmb_bg_family_m09_dc000.npz` ровно так же, как в
`cmb_gr_nl_control_20261216.py` (w >= -0.999, a >= 1e-4). До расчёта
проверяется, что CAMB на этой таблице воспроизводит z*, r*, rdrag фона.
Проверяется также, что `NonLinear == NonLinear_none`, `DoLensing == True`,
`max_l == 2708`, `max_eta_k == 36000`.

Запуск:
  python3 camb_gr_lin_lensed_control_20261216.py
"""
from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LINUX = HERE.parents[1]
DATA = LINUX / "Данные-КМВ"
import sys

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import cmb_gr_nl_control_20261216 as CTL  # noqa: E402

OUT_NPZ = DATA / "camb_gr_lin_lensed_control_20261216.npz"
OUT_JSON = DATA / "camb_gr_lin_lensed_control_20261216.json"
LMAX = 2508
LENS_POTENTIAL_ACCURACY = 2


def make_params(meta, at, wt):
    import camb
    from camb.initialpower import InitialPowerLaw

    p = camb.CAMBparams()
    p.set_cosmology(H0=100.0 * meta["h"],
                    ombh2=meta["ombh2"], omch2=meta["omch2"],
                    omk=0.0, tau=meta["tau"], mnu=0.0,
                    num_massive_neutrinos=0, nnu=meta["nnu"])
    p.DarkEnergy.set_w_a_table(at, wt)
    p.DarkEnergy.use_tabulated_w = True
    p.InitPower = InitialPowerLaw(As=CTL.A_S, ns=CTL.NS,
                                  pivot_scalar=CTL.K0)
    p.set_accuracy(AccuracyBoost=CTL.ACCURACY_BOOST)
    p.Accuracy.BessIntBoost = CTL.BESS_INT_BOOST
    p.set_for_lmax(LMAX,
                   lens_potential_accuracy=LENS_POTENTIAL_ACCURACY,
                   nonlinear=False)
    p.DoLensing = True
    from camb import model
    if p.NonLinear != model.NonLinear_none:
        raise RuntimeError(f"P2 reference must be linear, got {p.NonLinear}")
    return p


def main() -> int:
    t0 = time.time()
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    at, wt, meta = CTL.control_table(CTL.BG_PATH)
    print(f"фон {CTL.BG_PATH.name}: h={meta['h']} Om={meta['Om']} "
          f"ombh2={meta['ombh2']:.8f} omch2={meta['omch2']:.8f} "
          f"nnu={meta['nnu']} w(1)={meta['w_last']:.6f} "
          f"n_table={meta['w_table_n']}", flush=True)

    p = make_params(meta, at, wt)
    if not p.DoLensing:
        raise RuntimeError("DoLensing is not True")
    import camb
    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(lmax=LMAX, CMB_unit="muK",
                                      raw_cl=True)
    lens = res.get_lensed_scalar_cls(lmax=LMAX, CMB_unit="muK",
                                     raw_cl=True)
    pp = res.get_lens_potential_cls(lmax=LMAX, raw_cl=True)[:, 0]
    if unl.shape[0] < LMAX + 1 or lens.shape[0] < LMAX + 1:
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
    bgd = meta["bg_derived"]
    rel_der = {
        "zstar": derived["zstar"] / bgd["zstar"] - 1.0,
        "rstar": derived["rstar"] / bgd["rstar"] - 1.0,
        "rdrag": derived["rdrag"] / bgd["rdrag"] - 1.0,
    }
    for key, val in rel_der.items():
        if abs(val) > 1e-4:
            raise RuntimeError(f"CAMB background differs from bg in {key}: "
                               f"{val:.3e}")

    # Сверка с замороженным нелинзированным GR_lin: та же физика фона,
    # отличаются только DoLensing/точность линзирования. Пишем разницу,
    # не требуем побитовости (max_eta_k 6770 против 36000).
    rel_to_gr_lin = None
    gr_lin_path = DATA / "camb_gr_lin_control_20261216.npz"
    if gr_lin_path.exists():
        with np.load(gr_lin_path, allow_pickle=True) as g:
            rel_to_gr_lin = {}
            for tag, col in (("TT", 0), ("EE", 1), ("TE", 3)):
                ref = np.asarray(g[f"Cl_GR_lin_{tag}_uK2"], dtype=float)
                cur = unl[:LMAX + 1, col]
                m = ref != 0
                rel = np.abs(cur[m] / ref[m] - 1.0)
                rel_to_gr_lin[tag] = {
                    "max_abs": float(rel.max()),
                    "l_at_max": int(np.arange(LMAX + 1)[m][
                        int(np.argmax(rel))]),
                }

    params = dict(
        script="camb_gr_lin_lensed_control_20261216.py",
        camb_version=camb.__version__,
        background=CTL.BG_PATH.name,
        bg_sha256=meta["bg_sha256"],
        bg_md5=meta["bg_md5"],
        h=meta["h"],
        Om=meta["Om"],
        ombh2=meta["ombh2"],
        omch2=meta["omch2"],
        nnu=meta["nnu"],
        tau=meta["tau"],
        mnu=0.0,
        num_massive_neutrinos=0,
        As=CTL.A_S,
        ns=CTL.NS,
        pivot_scalar=CTL.K0,
        lmax=LMAX,
        AccuracyBoost=CTL.ACCURACY_BOOST,
        BessIntBoost=CTL.BESS_INT_BOOST,
        DarkEnergy="tabulated w(a) from bg npz, w >= -0.999, a >= 1e-4",
        w_table_n=meta["w_table_n"],
        w_a_min=meta["w_a_min"],
        w_clamp_low=meta["w_clamp_low"],
        w_last=meta["w_last"],
        w_min=meta["w_min"],
        w_max=meta["w_max"],
        w_raw_min=meta["w_raw_min"],
        w_raw_max=meta["w_raw_max"],
        w_n_clamped=meta["w_n_clamped"],
        w_table_sha256=meta["w_table_sha256"],
        label="GR_lin_lensed",
        DoLensing=True,
        lens_potential_accuracy=LENS_POTENTIAL_ACCURACY,
        non_linear="NonLinear_none",
        max_l_internal=int(p.max_l),
        max_eta_k_internal=float(p.max_eta_k),
        lens_output_margin=int(p.lens_output_margin),
        derived_params=derived,
        prereg="prereg_lensed_chi2_20261215.md §2 P2",
        prereg_sha256=CTL.sha256_file(CTL.PREREG),
    )
    if (int(p.max_l) != 2708 or float(p.max_eta_k) != 36000.0):
        raise RuntimeError(f"unexpected internal grid: max_l={p.max_l} "
                           f"max_eta_k={p.max_eta_k}")
    params_json = json.dumps(params, sort_keys=True)
    params_sha = hashlib.sha256(params_json.encode()).hexdigest()
    script_sha = CTL.sha256_file(Path(__file__).resolve())

    arrays = {
        "ls": np.arange(LMAX + 1, dtype=np.int32),
        "Cl_GR_lin_lens_TT_uK2": np.asarray(lens[:LMAX + 1, 0], float),
        "Cl_GR_lin_lens_EE_uK2": np.asarray(lens[:LMAX + 1, 1], float),
        "Cl_GR_lin_lens_TE_uK2": np.asarray(lens[:LMAX + 1, 3], float),
        "Cl_GR_lin_unl_TT_uK2": np.asarray(unl[:LMAX + 1, 0], float),
        "Cl_GR_lin_unl_EE_uK2": np.asarray(unl[:LMAX + 1, 1], float),
        "Cl_GR_lin_unl_TE_uK2": np.asarray(unl[:LMAX + 1, 3], float),
        "Cl_GR_lin_PP_linear": np.asarray(pp[:LMAX + 1], float),
        "params_json": np.array(params_json),
        "params_sha256": np.array(params_sha),
        "note": np.array(
            "Линейный линзированный CAMB на фоне контроля "
            "cmb_bg_family_m09_dc000 (табличная w(a), N_eff=2.934) для P2 "
            "пререгистрации 2.15; NonLinear_none, DoLensing=True, "
            "lmax=2508. Отдельный файл; GR_NL и GR_lin не перезаписаны."),
    }
    tmp = OUT_NPZ.with_name(OUT_NPZ.name + ".tmp")
    with tmp.open("wb") as stream:
        np.savez_compressed(stream, **arrays)
        stream.flush()
    tmp.replace(OUT_NPZ)
    npz_info = {
        "path": str(OUT_NPZ.relative_to(LINUX.parent)),
        "size": OUT_NPZ.stat().st_size,
        "sha256": CTL.sha256_file(OUT_NPZ),
        "md5": CTL.md5_file(OUT_NPZ),
    }
    out = {
        "status": "linear lensed GR control reference for prereg 2.15 P2; "
                  "frozen before opening family 2708+tail",
        "date": "16.12.2026",
        "started_utc": started,
        "finished_utc": datetime.now(timezone.utc).isoformat(
            timespec="seconds"),
        "elapsed_sec": time.time() - t0,
        "script_sha256": script_sha,
        "prereg_sha256": CTL.sha256_file(CTL.PREREG),
        "params": params,
        "params_sha256": params_sha,
        "file": npz_info,
        "background_check": {
            "bg_derived": bgd,
            "camb_derived": derived,
            "rel_camb_minus_bg": rel_der,
        },
        "rel_lensed_call_unlensed_vs_frozen_GR_lin": rel_to_gr_lin,
        "checks": {
            "NonLinear": str(p.NonLinear),
            "DoLensing": bool(p.DoLensing),
            "max_l": int(p.max_l),
            "max_eta_k": float(p.max_eta_k),
            "lens_output_margin": int(p.lens_output_margin),
            "limber_phi_lmin": int(p.SourceTerms.limber_phi_lmin),
        },
        "note": (
            "Опорный спектр P2 (линзированный линейный CAMB на фоне "
            "контроля). Посчитан до открытия семейного 2708+tail; числа "
            "семьи не открывались. Не заменяет GR_lin (DoLensing=False) "
            "для гибрида A."),
    }
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({
        "elapsed_sec": out["elapsed_sec"],
        "checks": out["checks"],
        "derived": derived,
        "rel_der": rel_der,
        "rel_to_gr_lin": rel_to_gr_lin,
        "file": npz_info,
        "json": str(OUT_JSON.relative_to(LINUX.parent)),
    }, indent=1, ensure_ascii=False))
    print("saved", OUT_JSON, OUT_NPZ)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
