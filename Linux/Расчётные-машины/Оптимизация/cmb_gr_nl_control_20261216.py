"""Контроль χ²(GR,NL) на 613 бинах plik_lite до открытия семейного числа.

Пререгистрация 2.15 (`prereg_lensed_chi2_20261215.md`, §3):
  * фон контроля — `cmb_bg_family_m09_dc000.npz` (h = 0.6706,
    Ωm = 0.3165, табличная w(a), N_eff = 2.934);
  * C_l^GR,NL — CAMB 2.0.5 с halofit и линзированием (NonLinear_lens,
    Halofit/halofit_version=mead2020, lens_potential_accuracy=2);
  * C_l^GR,lin — тот же фон без halofit и линзирования;
  * `plik_lite_v22_TTTEEE`, 613 бинов, полная ковариация 613×613,
    те же `bweight`, `blmin/blmax`, `L0 = 30`, что и в 2.0/2.3;
  * χ²(GR,NL) считается и пишется отдельным JSON до открытия
    семейного числа; официальная лучшая модель (`584.29/613`) —
    только кросс-чек.

Табличная w(a) строится из сохранённого фона контроля ровно так же,
как в `peak_shift_alpha_20261213.py` (исправленный баг 13.12.2026:
обрезка в -0.999, а не в -1).  Параметры плотности берутся из того же
npz: h, ombh2 = Ob*h^2, omch2 = Oc*h^2, nnu = neff.  До расчёта χ²
проверяется, что CAMB на этой таблице воспроизводит z*, r*, rdrag
фона.

Запуск:
  python3 cmb_gr_nl_control_20261216.py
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
DIAG = HERE / "диагностика_20261212"
if str(DIAG) not in sys.path:
    sys.path.insert(0, str(DIAG))
import planck_lite_model_chi2_full_20261212 as PL  # noqa: E402

BG_PATH = DATA / "cmb_bg_family_m09_dc000.npz"
PREREG = LINUX / "Отчёты-расчётов/prereg_lensed_chi2_20261215.md"
OUT_JSON = DATA / "chi2_gr_nl_control_20261216.json"
OUT_NL_NPZ = DATA / "camb_gr_nl_control_20261216.npz"
OUT_LIN_NPZ = DATA / "camb_gr_lin_control_20261216.npz"
LMAX = 2508
ACCURACY_BOOST = 2.0
BESS_INT_BOOST = 10.0
LENS_POTENTIAL_ACCURACY = 2
A_S, NS, K0 = 2.1e-9, 0.965, 0.05
W_A_MIN = 1e-4
W_CLAMP = -0.999
BANDS = ((30, 500), (501, 800), (801, 1500), (1501, 2508))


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


def control_table(bg_path: Path):
    with np.load(bg_path) as g:
        a = np.asarray(g["a"], dtype=float)
        hconf = np.asarray(g["H_conf"], dtype=float)
        rho = sum(np.asarray(g[k], dtype=float)
                  for k in ("rho_c", "rho_b", "rho_g", "rho_nu"))
        h = float(g["h"])
        ob = float(g["Ob"])
        oc = float(g["Oc"])
        nnu = float(g["neff"])
        om = float(g["Om"]) if "Om" in g.files else None
        bg_derived = {
            "zstar": float(g["zstar"]),
            "rstar": float(g["rstar"]),
            "rdrag": float(g["rdrag"]),
        }
    rho_phi = 3.0 * hconf**2 / a**2 - rho
    with np.errstate(divide="ignore", invalid="ignore"):
        w = -1.0 - np.gradient(np.log(rho_phi), np.log(a)) / 3.0
    keep = (a >= W_A_MIN) & np.isfinite(w)
    at = np.ascontiguousarray(a[keep], dtype=np.float64)
    w_raw = np.asarray(w[keep], dtype=np.float64)
    wt = np.ascontiguousarray(np.maximum(w_raw, W_CLAMP),
                              dtype=np.float64)
    w_table_sha = hashlib.sha256(at.tobytes() + wt.tobytes()).hexdigest()
    meta = {
        "bg_sha256": sha256_file(bg_path),
        "bg_md5": md5_file(bg_path),
        "h": h,
        "Om": om,
        "ombh2": ob * h * h,
        "omch2": oc * h * h,
        "nnu": nnu,
        "tau": 0.054,
        "w_a_min": W_A_MIN,
        "w_clamp_low": W_CLAMP,
        "w_table_n": int(len(at)),
        "w_a_first": float(at[0]),
        "w_a_last": float(at[-1]),
        "w_first": float(wt[0]),
        "w_last": float(wt[-1]),
        "w_min": float(wt.min()),
        "w_max": float(wt.max()),
        "w_raw_min": float(w_raw.min()),
        "w_raw_max": float(w_raw.max()),
        "w_n_clamped": int(np.sum(w_raw < W_CLAMP)),
        "w_table_sha256": w_table_sha,
        "bg_derived": bg_derived,
    }
    return at, wt, meta


def make_params(meta, at, wt, *, nonlinear_lensing: bool):
    import camb
    from camb import model
    from camb.initialpower import InitialPowerLaw

    p = camb.CAMBparams()
    p.set_cosmology(H0=100.0 * meta["h"],
                    ombh2=meta["ombh2"], omch2=meta["omch2"],
                    omk=0.0, tau=meta["tau"], mnu=0.0,
                    num_massive_neutrinos=0, nnu=meta["nnu"])
    p.DarkEnergy.set_w_a_table(at, wt)
    p.DarkEnergy.use_tabulated_w = True
    p.InitPower = InitialPowerLaw(As=A_S, ns=NS, pivot_scalar=K0)
    p.set_accuracy(AccuracyBoost=ACCURACY_BOOST)
    p.Accuracy.BessIntBoost = BESS_INT_BOOST
    if nonlinear_lensing:
        p.set_for_lmax(LMAX, lens_potential_accuracy=LENS_POTENTIAL_ACCURACY,
                       nonlinear=True)
        p.DoLensing = True
        if p.NonLinear not in (model.NonLinear_lens, model.NonLinear_both):
            raise RuntimeError(f"expected nonlinear lensing, got {p.NonLinear}")
    else:
        p.set_for_lmax(LMAX, lens_potential_accuracy=0, nonlinear=False)
        p.DoLensing = False
        if p.NonLinear != model.NonLinear_none:
            raise RuntimeError(f"expected linear spectrum, got {p.NonLinear}")
    return p


def spectra_block(p, lensed: bool):
    import camb
    res = camb.get_results(p)
    if lensed:
        cls = res.get_lensed_scalar_cls(lmax=LMAX, CMB_unit="muK",
                                        raw_cl=True)
    else:
        cls = res.get_cmb_power_spectra(
            p, CMB_unit="muK", raw_cl=True)["unlensed_scalar"]
    if cls.shape[0] < LMAX + 1:
        raise RuntimeError(f"CAMB returned only {cls.shape[0]} multipoles")
    d = res.get_derived_params()
    zs = float(d["zstar"])
    chi = float(res.angular_diameter_distance(zs)) * (1.0 + zs)
    derived = {
        "zstar": zs,
        "rstar": float(d["rstar"]),
        "rdrag": float(d["rdrag"]),
        "chi_star_Mpc": chi,
    }
    return {
        "TT": np.array(cls[:LMAX + 1, 0], dtype=float),
        "EE": np.array(cls[:LMAX + 1, 1], dtype=float),
        "TE": np.array(cls[:LMAX + 1, 3], dtype=float),
    }, derived


def save_npz(path: Path, spectra: dict, params_json: str,
             params_sha: str, note: str, prefix: str):
    tmp = path.with_name(path.name + ".tmp")
    arrays = {
        "ls": np.arange(LMAX + 1, dtype=np.int32),
        f"{prefix}_TT_uK2": spectra["TT"],
        f"{prefix}_EE_uK2": spectra["EE"],
        f"{prefix}_TE_uK2": spectra["TE"],
        "params_json": np.array(params_json),
        "params_sha256": np.array(params_sha),
        "note": np.array(note),
    }
    with tmp.open("wb") as stream:
        np.savez_compressed(stream, **arrays)
        stream.flush()
    tmp.replace(path)
    return {
        "path": str(path.relative_to(LINUX.parent)),
        "size": path.stat().st_size,
        "sha256": sha256_file(path),
        "md5": md5_file(path),
    }


def main() -> int:
    t0 = time.time()
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    at, wt, meta = control_table(BG_PATH)
    print(f"фон {BG_PATH.name}: h={meta['h']} Om={meta['Om']} "
          f"ombh2={meta['ombh2']:.8f} omch2={meta['omch2']:.8f} "
          f"nnu={meta['nnu']} w(1)={meta['w_last']:.6f} "
          f"n_table={meta['w_table_n']}", flush=True)

    p_lin = make_params(meta, at, wt, nonlinear_lensing=False)
    lin, der_lin = spectra_block(p_lin, lensed=False)
    print(f"линейный CAMB: {time.time()-t0:.1f}s; "
          f"z*={der_lin['zstar']:.6f} r*={der_lin['rstar']:.6f} "
          f"rdrag={der_lin['rdrag']:.6f}", flush=True)
    bgd = meta["bg_derived"]
    rel_der = {
        "zstar": der_lin["zstar"] / bgd["zstar"] - 1.0,
        "rstar": der_lin["rstar"] / bgd["rstar"] - 1.0,
        "rdrag": der_lin["rdrag"] / bgd["rdrag"] - 1.0,
    }
    for key, val in rel_der.items():
        if abs(val) > 1e-4:
            raise RuntimeError(f"CAMB background differs from bg in {key}: "
                               f"{val:.3e}")

    p_nl = make_params(meta, at, wt, nonlinear_lensing=True)
    nl, der_nl = spectra_block(p_nl, lensed=True)
    print(f"нелинейный линзированный CAMB: {time.time()-t0:.1f}s; "
          f"NonLinear={p_nl.NonLinear} "
          f"halofit={p_nl.NonLinearModel.get_halofit_version()}", flush=True)
    # Производные параметры фона на линзированном вызове те же
    # (различие ~1e-9 из-за разной точности интегрирования max_eta_k).
    for key in ("zstar", "rstar", "rdrag"):
        if abs(der_nl[key] / der_lin[key] - 1.0) > 1e-8:
            raise RuntimeError(f"derived {key} changed with lensing")

    # --- plik_lite: 613 бинов, полная ковариация -------------------------
    x, sig, cov, blmin, blmax, w = PL.load_planck()
    sel = PL.selected_bins(blmin, blmax)
    if len(sel) != 613:
        raise RuntimeError(f"expected 613 bins, found {len(sel)}")
    rows = np.arange(613)
    model = np.array([PL.bin_model(nl[tag], tag, j, blmin, blmax, w)
                      for tag, j in sel], dtype=float)
    model_lin = np.array([PL.bin_model(lin[tag], tag, j, blmin, blmax, w)
                          for tag, j in sel], dtype=float)
    lmax_bin = np.array([int(PL.window_l(tag, j, blmin, blmax)[0].max())
                         for tag, j in sel])
    lcent_bin = np.array([
        float(np.mean(PL.window_l(tag, j, blmin, blmax)[0]))
        for tag, j in sel])
    xx = x[rows]
    ss = sig[rows]
    cv = cov[np.ix_(rows, rows)]

    def chi2_vec(v, idx=None):
        if idx is None:
            idx = rows
        d = xx[idx] - v[idx]
        cc = cv[np.ix_(idx, idx)]
        return float(d @ np.linalg.solve(cc, d))

    def pack(idx):
        idx = np.asarray(idx, dtype=int)
        q = chi2_vec(model, idx)
        q_lin = chi2_vec(model_lin, idx)
        d = xx[idx] - model[idx]
        pull = d / ss[idx]
        return {
            "bins": int(len(idx)),
            "chi2": q,
            "chi2_per_bin": q / len(idx) if len(idx) else None,
            "chi2_GR_lin": q_lin,
            "chi2_per_bin_GR_lin": q_lin / len(idx) if len(idx) else None,
            "delta_chi2_NL_minus_lin": q - q_lin,
            "rms_pull": float(np.sqrt(np.mean(pull ** 2))) if len(idx) else None,
            "max_abs_pull": float(np.abs(pull).max()) if len(idx) else None,
        }

    chi_nl = chi2_vec(model)
    chi_lin = chi2_vec(model_lin)
    # Кросс-чек инструмента: официальная лучшая модель Планка.
    th = PL.load_theory(
        PL.BASE + "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    best = np.array([PL.bin_model(th[tag], tag, j, blmin, blmax, w)
                     for tag, j in sel], dtype=float)
    chi_best = chi2_vec(best)

    per_block = {}
    for tag in ("TT", "TE", "EE"):
        idx = np.array([i for i, (t, _) in enumerate(sel) if t == tag])
        per_block[tag] = pack(idx)

    domains_idx = {
        "full_613": rows,
        "linear_lmax_le_1000": np.flatnonzero(lmax_bin <= 1000),
        "nonlinear_lmax_gt_1000": np.flatnonzero(lmax_bin > 1000),
        "lmax_le_1500": np.flatnonzero(lmax_bin <= 1500),
    }
    expected = {
        "full_613": 613,
        "linear_lmax_le_1000": 342,
        "nonlinear_lmax_gt_1000": 271,
        "lmax_le_1500": 507,
    }
    for name, idx in domains_idx.items():
        if len(idx) != expected[name]:
            raise RuntimeError(
                f"domain {name}: {len(idx)} bins, expected {expected[name]}")
    domains = {name: pack(idx) for name, idx in domains_idx.items()}

    bands = {}
    for lo, hi in BANDS:
        idx = np.flatnonzero((lcent_bin >= lo) & (lcent_bin <= hi))
        if len(idx):
            bands[f"{lo}-{hi}"] = pack(idx)

    pull = (xx - model) / ss
    order = np.argsort(-np.abs(pull))
    top = []
    for i in order[:12]:
        tag, j = sel[int(i)]
        lwin = PL.window_l(tag, j, blmin, blmax)[0]
        top.append({
            "tag": tag,
            "bin": int(j),
            "l_centroid": float(np.mean(lwin)),
            "l_max": int(lwin.max()),
            "row": int(rows[int(i)]),
            "data": float(xx[int(i)]),
            "model_GR_NL": float(model[int(i)]),
            "model_GR_lin": float(model_lin[int(i)]),
            "pull_GR_NL": float(pull[int(i)]),
            "pull_GR_lin": float((xx[int(i)] - model_lin[int(i)])
                                 / ss[int(i)]),
        })

    params_common = {
        "script": "cmb_gr_nl_control_20261216.py",
        "camb_version": __import__("camb").__version__,
        "background": BG_PATH.name,
        "bg_sha256": meta["bg_sha256"],
        "bg_md5": meta["bg_md5"],
        "h": meta["h"],
        "Om": meta["Om"],
        "ombh2": meta["ombh2"],
        "omch2": meta["omch2"],
        "nnu": meta["nnu"],
        "tau": meta["tau"],
        "mnu": 0.0,
        "num_massive_neutrinos": 0,
        "As": A_S,
        "ns": NS,
        "pivot_scalar": K0,
        "lmax": LMAX,
        "AccuracyBoost": ACCURACY_BOOST,
        "BessIntBoost": BESS_INT_BOOST,
        "DarkEnergy": "tabulated w(a) from bg npz, w >= -0.999, a >= 1e-4",
        "w_table_n": meta["w_table_n"],
        "w_a_min": meta["w_a_min"],
        "w_clamp_low": meta["w_clamp_low"],
        "w_last": meta["w_last"],
        "w_min": meta["w_min"],
        "w_max": meta["w_max"],
        "w_raw_min": meta["w_raw_min"],
        "w_raw_max": meta["w_raw_max"],
        "w_n_clamped": meta["w_n_clamped"],
        "w_table_sha256": meta["w_table_sha256"],
    }
    params_nl = dict(params_common,
        label="GR_NL",
        DoLensing=True,
        lens_potential_accuracy=LENS_POTENTIAL_ACCURACY,
        non_linear="NonLinear_lens (halofit: Halofit, halofit_version="
                   + str(p_nl.NonLinearModel.get_halofit_version()) + ")",
        max_l_internal=int(p_nl.max_l),
        max_eta_k_internal=float(p_nl.max_eta_k),
        lens_output_margin=int(p_nl.lens_output_margin),
        derived_params=der_nl,
    )
    params_lin = dict(params_common,
        label="GR_lin",
        DoLensing=False,
        lens_potential_accuracy=0,
        non_linear="NonLinear_none",
        max_l_internal=int(p_lin.max_l),
        max_eta_k_internal=float(p_lin.max_eta_k),
        lens_output_margin=int(p_lin.lens_output_margin),
        derived_params=der_lin,
    )
    # Закрытая система: в коде нет переноса одного режима в другой.
    from camb import model as camb_model
    if p_nl.NonLinear != camb_model.NonLinear_lens:
        raise RuntimeError(f"GR_NL mode is {p_nl.NonLinear}")
    if p_lin.NonLinear != camb_model.NonLinear_none:
        raise RuntimeError(f"GR_lin mode is {p_lin.NonLinear}")
    if not p_nl.DoLensing or p_lin.DoLensing:
        raise RuntimeError("DoLensing flags broken")
    script_sha = sha256_file(Path(__file__).resolve())
    prereg_sha = sha256_file(PREREG) if PREREG.exists() else None
    params_nl_json = json.dumps(params_nl, sort_keys=True)
    params_lin_json = json.dumps(params_lin, sort_keys=True)
    params_nl_sha = hashlib.sha256(params_nl_json.encode()).hexdigest()
    params_lin_sha = hashlib.sha256(params_lin_json.encode()).hexdigest()

    nl_file = save_npz(
        OUT_NL_NPZ, nl, params_nl_json, params_nl_sha,
        "GR,NL контроль на фоне cmb_bg_family_m09_dc000 (табличная w(a), "
        "N_eff=2.934): CAMB 2.0.5, halofit (mead2020) + линзирование, "
        "lmax=2508. Новый отдельный файл; старые нелинейные массивы не "
        "перезаписаны.", "Cl_GR_NL")
    lin_file = save_npz(
        OUT_LIN_NPZ, lin, params_lin_json, params_lin_sha,
        "GR,lin контроль на фоне cmb_bg_family_m09_dc000: CAMB 2.0.5, "
        "NonLinear_none, DoLensing=False, lmax=2508. Отдельный линейный "
        "эталон для гибрида A.", "Cl_GR_lin")

    out = {
        "status": "control GR,NL before opening family number",
        "date": "16.12.2026",
        "started_utc": started,
        "finished_utc": datetime.now(timezone.utc).isoformat(
            timespec="seconds"),
        "elapsed_sec": time.time() - t0,
        "prereg": "prereg_lensed_chi2_20261215.md §3",
        "prereg_sha256": prereg_sha,
        "script_path": "Linux/Расчётные-машины/Оптимизация/"
                       "cmb_gr_nl_control_20261216.py",
        "script_sha256": script_sha,
        "likelihood": "plik_lite_v22_TTTEEE",
        "bins_total": 613,
        "lmax_model": LMAX,
        "params": {"GR_NL": params_nl, "GR_lin": params_lin},
        "params_sha256": {"GR_NL": params_nl_sha, "GR_lin": params_lin_sha},
        "files": {"GR_NL": nl_file, "GR_lin": lin_file},
        "background_check": {
            "bg_derived": bgd,
            "camb_derived_GR_lin": der_lin,
            "camb_derived_GR_NL": der_nl,
            "rel_camb_GR_lin_minus_bg": rel_der,
        },
        "chi2_GR_NL": chi_nl,
        "chi2_GR_lin": chi_lin,
        "dof": 613,
        "chi2_per_dof_GR_NL": chi_nl / 613.0,
        "chi2_per_dof_GR_lin": chi_lin / 613.0,
        "domains": domains,
        "per_block": per_block,
        "bands": bands,
        "rms_pull": float(np.sqrt(np.mean(pull ** 2))),
        "max_abs_pull": float(np.abs(pull).max()),
        "max_abs_pull_bin": [top[0]["tag"], top[0]["bin"]],
        "max_abs_pull_l": top[0]["l_centroid"],
        "ratio_median_model_over_data": float(np.median(model / xx)),
        "top_pulls": top,
        "tool_check_best_fit_chi2": chi_best,
        "tool_check_best_fit_dof": 613,
        "tool_check_best_fit_chi2_per_dof": chi_best / 613.0,
        "note": (
            "Контроль χ²(GR,NL) посчитан до открытия семейного числа. "
            "Статистика вердикта — Δχ² = χ²(A) − χ²(GR,NL) на тех же "
            "613 бинах и полной ковариации. Официальная лучшая модель "
            "Планка — только кросс-чек инструмента, не база."
        ),
    }
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({
        "chi2_GR_NL": chi_nl,
        "chi2_per_dof_GR_NL": chi_nl / 613.0,
        "chi2_GR_lin": chi_lin,
        "domains": {k: {"bins": v["bins"], "chi2": v["chi2"]}
                    for k, v in domains.items()},
        "per_block": {k: {"bins": v["bins"], "chi2": v["chi2"]}
                      for k, v in per_block.items()},
        "bands": {k: {"bins": v["bins"], "chi2": v["chi2"]}
                  for k, v in bands.items()},
        "max_abs_pull": float(np.abs(pull).max()),
        "max_abs_pull_bin": [top[0]["tag"], top[0]["bin"],
                             top[0]["l_centroid"]],
        "best_fit_chi2": chi_best,
        "background_rel": rel_der,
        "files": {"GR_NL": nl_file, "GR_lin": lin_file},
        "json": str(OUT_JSON.relative_to(LINUX.parent)),
    }, indent=1, ensure_ascii=False))
    print("saved", OUT_JSON)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
