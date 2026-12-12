"""Контроли к χ² семейной модели на plik_lite: та же подвыборка бинов.

Сравниваются четыре спектра на одном и том же частичном векторе
(507 бинов с окном l <= 1500):

  family        — V3, линейный (без линзирования) спектр семьи;
  unlensed_camb — ΛCDM с теми же параметрами, без линзирования;
  lensed_camb   — ΛCDM с теми же параметрами, с линзированием;
  planck_best_fit — официальная лучшая модель Планка (файл theory_cl).

Разложение избытка family − best_fit:
  (best_fit -> lensed_camb)  — цена фиксированных параметров;
  (lensed_camb -> unlensed)  — вклад линзирования;
  (unlensed -> family)       — собственное отличие семьи.

Это диагностика, не вердикт: χ² не закрывает критерий 4.
"""
import json
import numpy as np
import camb
from camb.initialpower import InitialPowerLaw

import planck_lite_model_chi2_20261212 as m

OUT = ("/root/Field-Exhale/Linux/Данные-КМВ/"
       "planck_lite_controls_20261212.json")
A_S, NS, K0 = 2.1e-9, 0.965, 0.05


def camb_spectra(lensed):
    p = camb.CAMBparams()
    p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200,
                    omk=0.0, tau=0.054, mnu=0.0,
                    num_massive_neutrinos=0)
    p.set_for_lmax(m.LMAX_MODEL, lens_potential_accuracy=1)
    p.DoLensing = lensed
    p.set_accuracy(AccuracyBoost=2.0)
    p.InitPower = InitialPowerLaw(As=A_S, ns=NS, pivot_scalar=K0)
    r = camb.get_results(p)
    key = "lensed_scalar" if lensed else "unlensed_scalar"
    cls = r.get_cmb_power_spectra(p, CMB_unit="muK", raw_cl=True)[key]
    return {
        "TT": np.r_[np.nan, np.nan, cls[2:, 0]],
        "EE": np.r_[np.nan, np.nan, cls[2:, 1]],
        "TE": np.r_[np.nan, np.nan, cls[2:, 3]],
    }


def main():
    x, sig, cov, blmin, blmax, w = m.load_planck()
    sel = m.selected_bins(blmin, blmax)
    rows = np.array([{"TT": 0, "TE": m.N_TT,
                      "EE": m.N_TT + m.N_TE}[t] + j for t, j in sel])
    xx = x[rows]
    ss = sig[rows]
    cv = cov[np.ix_(rows, rows)]

    cl, ls = m.model_arrays()
    family = np.array([m.bin_model(cl[t], t, j, blmin, blmax, w)
                       for t, j in sel])

    th = m.load_theory(
        m.BASE + "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    best = np.array([m.bin_model(th[t], t, j, blmin, blmax, w)
                     for t, j in sel])

    unl = camb_spectra(False)
    len_ = camb_spectra(True)
    unlensed = np.array([m.bin_model(unl[t], t, j, blmin, blmax, w)
                         for t, j in sel])
    lensed = np.array([m.bin_model(len_[t], t, j, blmin, blmax, w)
                       for t, j in sel])

    def chi(v, idx=None):
        if idx is None:
            idx = np.arange(len(xx))
        cc = cv[np.ix_(idx, idx)]
        d = xx[idx] - v[idx]
        return float(d @ np.linalg.solve(cc, d))

    bands = [(30, 500), (501, 800), (801, m.LMAX_MODEL),
             (30, 800), (30, m.LMAX_MODEL)]
    models = {"family": family, "unlensed_camb": unlensed,
              "lensed_camb": lensed, "planck_best_fit": best}
    out = {"bins": len(rows), "lmax_model": m.LMAX_MODEL,
           "models": {}, "bands": {}, "delta": {}}
    for name, v in models.items():
        blk = {}
        for tag in ("TT", "TE", "EE"):
            idx = np.array([i for i, (t, _) in enumerate(sel) if t == tag])
            q = chi(v, idx)
            blk[tag] = {"bins": len(idx), "chi2": q,
                        "chi2_per_bin": q / len(idx)}
        out["models"][name] = {
            "chi2": chi(v),
            "dof": len(rows),
            "chi2_per_dof": chi(v) / len(rows),
            "blocks": blk,
        }
    for lo, hi in bands:
        key = f"{lo}_{hi}"
        out["bands"][key] = {}
        for name, v in models.items():
            idx = np.array([i for i, (t, j) in enumerate(sel)
                            if lo <= np.mean(
                                m.window_l(t, j, blmin, blmax)[0]) <= hi])
            q = chi(v, idx)
            out["bands"][key][name] = {
                "bins": len(idx), "chi2": q,
                "chi2_per_bin": q / len(idx),
            }
    out["delta"] = {
        "family_minus_best_fit": chi(family) - chi(best),
        "lensed_minus_best_fit": chi(lensed) - chi(best),
        "unlensed_minus_lensed": chi(unlensed) - chi(lensed),
        "family_minus_unlensed": chi(family) - chi(unlensed),
    }
    out["decomposition_note"] = (
        "family - best_fit = (lensed_camb - best_fit) + "
        "(unlensed_camb - lensed_camb) + (family - unlensed_camb)")

    pull = (xx - family) / ss
    top = []
    for i in np.argsort(-np.abs(pull))[:12]:
        t, j = sel[i]
        l = float(np.mean(m.window_l(t, j, blmin, blmax)[0]))
        top.append({
            "tag": t, "l": l, "row": int(rows[i]),
            "data": float(xx[i]), "family": float(family[i]),
            "unlensed_camb": float(unlensed[i]),
            "lensed_camb": float(lensed[i]),
            "planck_best_fit": float(best[i]),
            "pull_family": float(pull[i]),
            "pull_unlensed": float((xx[i] - unlensed[i]) / ss[i]),
            "pull_lensed": float((xx[i] - lensed[i]) / ss[i]),
            "pull_best_fit": float((xx[i] - best[i]) / ss[i]),
        })
    out["top_pulls"] = top

    print(json.dumps(out, indent=1, ensure_ascii=False))
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("saved", OUT)


if __name__ == "__main__":
    main()
