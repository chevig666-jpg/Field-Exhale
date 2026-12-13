"""Линзирование семейного спектра: прокси, чтобы измерить ставку.

Полного линзированного семейного спектра нет: в прогоне 11b не сохранён
Weyl-перенос, а CAMB не умеет линзировать внешний `C_l`. Скрипт отвечает
на дешёвый вопрос: **насколько линзирование вообще меняет 613-биновый
χ²** и стоит ли гонять полный Weyl-перенос.

Две схемы переноса линзирования с CAMB-прокси (`h = 0,6733`,
`omch2 = 0,12·(1+ε)`, `N_eff = 2,994`):

- `additive` (по умолчанию): `C_l^fam,lens = C_l^fam,unl + (C_l^CAMB,lens −
  C_l^CAMB,unl)`. Не делит на ноль у TE-нулей — безопасная схема.
- `multiplicative`: `C_l^fam · R_l`, `R_l = C_l^lens/C_l^unl`; у TE-нулей
  отношение мусорное, поэтому оставлено только для сравнения.

Чувствительность к шаблону: масштаб `s` перед разностью,
`s ∈ {0; 0,8; 1,0; 1,2}`. `s = 0` — контроль без линзирования и он обязан
воспроизвести `1240,5607310825405` из
`planck_lite_model_chi2_full_20261212.json`.

Это ⚠️ прокси, не канон: шаблон взят из ΛCDM-прокси, а не из семейного
Weyl-переноса; ошибка шаблона — порядка отличия роста семьи от ΛCDM в
зоне линзирования, то есть несколько процентов от `ΔC_l`, что даёт
≲0,5% к `C_l`. Для ответа «стоит ли овчинка выделки» этого достаточно;
для канона — нет.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np

BASE = Path("/root/Field-Exhale/Linux/Данные-КМВ")
TOOL = (Path("/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация/"
             "диагностика_20261212/planck_lite_model_chi2_full_20261212.py"))
OUT = BASE / "lensing_proxy_20261213.json"
LMAX = 2508
H = 0.6733
OMBH2 = 0.02237
OMCH2 = 0.1200
EPS = 0.0553264
NNU = 2.994
A_S = 2.1e-9
NS = 0.965
K0 = 0.05
CONTROL = 1240.5607310825405
SCALES = (0.0, 0.8, 1.0, 1.2)


def load_tool():
    spec = importlib.util.spec_from_file_location("chi2mod", TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def camb_triple():
    import camb
    from camb.initialpower import InitialPowerLaw

    p = camb.CAMBparams()
    p.set_cosmology(H0=100.0 * H, ombh2=OMBH2,
                    omch2=OMCH2 * (1.0 + EPS), omk=0.0, tau=0.054,
                    mnu=0.0, num_massive_neutrinos=0, nnu=NNU)
    p.set_for_lmax(LMAX + 50, lens_potential_accuracy=2)
    p.DoLensing = True
    p.set_accuracy(AccuracyBoost=2.0)
    p.Accuracy.BessIntBoost = 10.0
    p.InitPower = InitialPowerLaw(As=A_S, ns=NS, pivot_scalar=K0)
    res = camb.get_results(p)
    unl = res.get_cmb_power_spectra(
        p, lmax=LMAX, CMB_unit="muK", raw_cl=True)["unlensed_scalar"]
    lens = res.get_cmb_power_spectra(
        p, lmax=LMAX, CMB_unit="muK", raw_cl=True)["lensed_scalar"]
    phi = res.get_lens_potential_cls(lmax=LMAX)
    return unl, lens, phi[:, 0]


IDX = {"TT": 0, "EE": 1, "TE": 3}


def delta_cl(unl, lens):
    return {tag: lens[:, i] - unl[:, i] for tag, i in IDX.items()}


def ratio(unl, lens, floor=0.02):
    """R_l = C_l^lens/C_l^unl; у TE только там, где |C_TE| не у нуля."""
    out = {}
    for tag, i in IDX.items():
        u = unl[:, i]
        v = lens[:, i]
        r = np.ones_like(u)
        if tag == "TE":
            norm = np.sqrt(np.abs(unl[:, 0] * unl[:, 1]))
            m = norm > 0
            ok = np.zeros_like(u, dtype=bool)
            ok[m] = np.abs(u[m]) > floor * norm[m]
        else:
            ok = u > 0
        r[ok] = v[ok] / u[ok]
        out[tag] = r
    return out


def main() -> int:
    mod = load_tool()
    x, sig, cov, blmin, blmax, w = mod.load_planck()
    sel = mod.selected_bins(blmin, blmax)
    if len(sel) != 613:
        raise SystemExit(f"expected 613 bins, got {len(sel)}")
    rows = np.arange(613)
    cv = cov[np.ix_(rows, rows)]

    cl, ls = mod.model_arrays()
    unl, lens, pot = camb_triple()
    dcl = delta_cl(unl, lens)
    rat = ratio(unl, lens)

    def binned(clv):
        return np.array([mod.bin_model(clv[tag], tag, j, blmin, blmax, w)
                         for tag, j in sel])

    def chi2_of(m):
        d = x[rows] - m
        return float(d @ np.linalg.solve(cv, d)), d

    bf_th = mod.load_theory(
        Path(mod.BASE) / "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    m_bf = np.array([mod.bin_model(bf_th[tag], tag, j, blmin, blmax, w)
                     for tag, j in sel])
    chi_bf, _ = chi2_of(m_bf)

    m_unl = binned(cl)
    chi_unl, d_unl = chi2_of(m_unl)

    curves = {}
    for s in SCALES:
        clv = {}
        for tag in ("TT", "EE", "TE"):
            arr = np.array(cl[tag], copy=True)
            dd = np.zeros_like(arr)
            dd[2:LMAX + 1] = dcl[tag][2:LMAX + 1]
            clv[tag] = arr + s * dd
        m = binned(clv)
        chi, d = chi2_of(m)
        curves[f"{s:g}"] = {"m": m, "chi": chi, "d": d}

    m_mult = binned({tag: cl[tag] * np.concatenate(
        [np.ones(2), rat[tag][2:LMAX + 1]]) for tag in ("TT", "EE", "TE")})
    chi_mult, _ = chi2_of(m_mult)

    per = {}
    for tag in ("TT", "TE", "EE"):
        r = np.array([i for i, (t, _) in enumerate(sel) if t == tag])
        sub = cv[np.ix_(r, r)]
        per[tag] = {}
        for key, cur in curves.items():
            per[tag][key] = float(cur["d"][r] @ np.linalg.solve(sub, cur["d"][r]))
        per[tag]["multiplicative"] = float(
            (x[rows][r] - m_mult[r]) @ np.linalg.solve(
                sub, x[rows][r] - m_mult[r]))

    bands = {}
    for lo, hi in ((30, 500), (501, 800), (801, 1500), (1501, 2508)):
        r = np.array([i for i, (t, j) in enumerate(sel)
                      if lo <= float(np.mean(
                          mod.window_l(t, j, blmin, blmax)[0])) <= hi])
        if not len(r):
            continue
        sub = cv[np.ix_(r, r)]
        bands[f"{lo}-{hi}"] = {
            key: float(cur["d"][r] @ np.linalg.solve(sub, cur["d"][r]) / len(r))
            for key, cur in curves.items()
        }
        bands[f"{lo}-{hi}"]["multiplicative"] = float(
            (x[rows][r] - m_mult[r]) @ np.linalg.solve(
                sub, x[rows][r] - m_mult[r]) / len(r))

    m1 = curves["1"]["m"]
    rel = m1 / m_bf - 1.0
    per_tag_rel = {}
    for tag in ("TT", "TE", "EE"):
        r = np.array([i for i, (t, _) in enumerate(sel) if t == tag])
        per_tag_rel[tag] = {
            "rms_pct": float(100.0 * np.sqrt(np.mean(rel[r] ** 2))),
            "max_pct": float(100.0 * np.max(np.abs(rel[r]))),
        }

    out = {
        "script": "lensing_proxy_chi2_20261213.py",
        "date": "13.12.2026",
        "status": "proxy, not canon",
        "note": ("C_l^fam,lens = C_l^fam,unl + s*(C_l^CAMB,lens - "
                 "C_l^CAMB,unl) for s in 0/0.8/1.0/1.2. The template is "
                 "Lambda-CDM at the family proxy cosmology, not the family "
                 "Weyl transfer."),
        "proxy": {"h": H, "ombh2": OMBH2, "omch2": OMCH2 * (1.0 + EPS),
                  "nnu": NNU, "tau": 0.054, "As": A_S, "ns": NS, "k0": K0},
        "delta_cl_pct": {
            tag: {"l500": float(100.0 * dcl[tag][500] / unl[500, IDX[tag]]),
                  "l1000": float(100.0 * dcl[tag][1000] / unl[1000, IDX[tag]]),
                  "l2000": float(100.0 * dcl[tag][2000] / unl[2000, IDX[tag]])}
            for tag in ("TT", "EE", "TE")
        },
        "chi2_planck_bestfit": chi_bf,
        "chi2_unlensed": chi_unl,
        "control_expected": CONTROL,
        "control_ok": bool(abs(chi_unl - CONTROL) < 1e-6),
        "chi2_by_scale": {k: v["chi"] for k, v in curves.items()},
        "chi2_per_bin_by_scale": {k: v["chi"] / 613.0 for k, v in curves.items()},
        "chi2_multiplicative": chi_mult,
        "delta_chi2_1_vs_0": curves["1"]["chi"] - chi_unl,
        "delta_chi2_1_vs_bestfit": curves["1"]["chi"] - chi_bf,
        "per_channel": per,
        "bands_per_bin": bands,
        "family_lensed_vs_planck_bestfit": per_tag_rel,
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("saved", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
