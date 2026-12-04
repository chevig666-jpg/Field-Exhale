"""Эталон CAMB для машины 11b: TT/TE/EE на заданной космологии.

Запускать ТОЛЬКО venv-питоном, где стоит camb:
    /tmp/opencode/venv/bin/python camb_ref.py --om 0.30 --h 0.70 --ob 0.02237
    /tmp/opencode/venv/bin/python camb_ref.py --family 1.5 0.1 B

Для семейного фона CAMB получает w(a) = w_eff(a) из узла солвера — это
фоновая сверка (жидкость DE, не скалярное поле), поэтому она годится как
контроль расстояний и положения пиков, но НЕ как расчёт семейных возмущений.

Выход: /tmp/opencode/run/camb_<tag>.json  (l, Dl_TT, Dl_TE, Dl_EE)
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)

RUN = "/tmp/opencode/run"


def spectra(pars, lmax=2500, lensed=True):
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=pars["H0"], ombh2=pars["ombh2"], omch2=pars["omch2"],
                    omk=0.0, tau=pars.get("tau", 0.054),
                    mnu=0.06, num_massive_neutrinos=1)
    p.set_for_lmax(lmax, lens_potential_accuracy=1)
    if pars.get("w") is not None:
        p.set_dark_energy(w=pars["w"], wa=pars.get("wa", 0.0),
                          cs2=pars.get("cs2", 1.0))
    from camb.initialpower import InitialPowerLaw
    p.set_initial_power(InitialPowerLaw(As=pars.get("As", 2.1e-9),
                                        ns=pars.get("ns", 0.965),
                                        pivot_scalar=0.05))
    res = camb.get_results(p)
    key = "lensed_scalar" if lensed else "unlensed_scalar"
    cls = res.get_cmb_power_spectra(p, CMB_unit="muK", raw_cl=False)[key]
    ls = np.arange(cls.shape[0])
    return dict(l=ls.tolist(),
                Dl_TT=cls[:, 0].tolist(),
                Dl_TE=cls[:, 1].tolist(),
                Dl_EE=cls[:, 3].tolist(),
                chi2_lcdm_note="Amplitude As свободна; сравнение — по форме, не по χ².")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--om", type=float, default=0.30)
    ap.add_argument("--h", type=float, default=0.70)
    ap.add_argument("--ob", type=float, default=0.02237)
    ap.add_argument("--oc", type=float, default=None)
    ap.add_argument("--family", nargs=3, default=None)
    ap.add_argument("--tag", default=None)
    a = ap.parse_args()

    ob = a.ob
    if a.oc is None:
        oc = a.om * a.h * a.h - ob
    else:
        oc = a.oc
    pars = dict(H0=100.0 * a.h, ombh2=ob, omch2=oc)

    if a.family:
        m, dc, br = float(a.family[0]), float(a.family[1]), a.family[2]
        import solver as S
        r = S.node(m, dc, br, ai=1e-5)
        # w_eff(a) из узла; CAMB берёт w(a) как функцию
        def w_of_a(av):
            av = np.atleast_1d(np.asarray(av, dtype=float))
            out = np.empty_like(av)
            for i, x in enumerate(av):
                u, xs, rc = S.state_at(r["_sol"], max(x, 1e-5))
                E2, y2, Or, Ob_, Oc_, we = S._derived(u, xs, rc, max(x, 1e-5), m)
                out[i] = np.clip(we, -0.9999, 0.3333)
            return out
        pars["w"] = w_of_a
        pars["H0"] = 100.0 * 0.70
        # плотности берём из узла при a=1
        u0, x0, rc0 = S.state_at(r["_sol"], 1.0)
        E2, y2, Or, Ob_, Oc_, we = S._derived(u0, x0, rc0, 1.0, m)
        pars["ombh2"] = Ob_ * (pars["H0"] / 100.0) ** 2
        pars["omch2"] = Oc_ * (pars["H0"] / 100.0) ** 2
        tag = a.tag or f"family_m{m}_dc{dc}_{br}"
    else:
        tag = a.tag or f"lcdm_om{a.om}_h{a.h}"

    out = spectra(pars)
    out["params"] = {k: (v if not callable(v) else "w(a) из узла") for k, v in pars.items()}
    os.makedirs(RUN, exist_ok=True)
    fn = os.path.join(RUN, f"camb_{tag}.json")
    with open(fn, "w", encoding="utf-8") as f:
        json.dump(out, f)
    print("записано:", fn)
    # краткая сводка пиков
    l = np.array(out["l"])
    dl = np.array(out["Dl_TT"])
    sel = (l >= 2) & (l <= 2500)
    i1 = np.argmax(dl[sel])
    print(f"  первый пик: l = {l[sel][i1]:.0f}, Dl = {dl[sel][i1]:.1f} мкК²")
    return 0


if __name__ == "__main__":
    sys.exit(main())
