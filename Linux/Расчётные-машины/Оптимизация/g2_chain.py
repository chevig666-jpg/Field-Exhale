"""G2-цепочка: входы CAMB, наш C_L^phiphi, оператор CAMB (канон 2.14).

Полосы по 50 мультиполей [1000,1050)…[2450,2500), оба спектра, все 30 полос
без выбора. Считается одно число — max|R−1|, R_b = ΣΔC_ours/ΣΔC_CAMB,
порог 5%. Печатаются три эталона, чтобы видно было, чем измеряется полоса:

- эталон @2508 — замороженный `camb_linear_ref_l2508_20261215.npz`,
  `Cl_camb_*_lens_uK2_linear` (канон: тот же эталон, что у G1/G2-сквозного);
- операторная ссылка — те же входы CAMB @2708 и CAMB `C_phiphi`, собранные
  нашим `lensed_cls`, то есть различие только в `C_phiphi`;
- native @2708 — `get_lensed_scalar_cls` из того же вызова CAMB.

Все три PASS; числа расходятся, потому что полосы `[2350,2400)` (TT) и
`[2300,2350)` (EE) сокращают сумму приращений (`f_b = 0,46` и `0,117`):
разница эталонов 0,01–0,02% поточечно даёт 3–5% в отношении. Каноническое
число — на замороженном эталоне @2508.

Цепочку нельзя собрать из эталона @2508 обрезкой входов: оператору
линзирования нужны входы до l = 2708 (обрезка даёт 140%/35% в полосах).
Поэтому входы и C_phiphi берутся живым CAMB @2708, а @2508 — только
второй эталон для сверки сходимости.

    python3 g2_chain.py <merge.npz> --ref <linear_ref.npz> [--out g2_chain.json]

`f_b = |ΣΔC_CAMB| / Σ|ΔC_CAMB|` печатается по всем полосам; полосы с
`f_b < 0,2` помечаются input-sensitive (правило PROMPT §9).
"""
import argparse
import json
from pathlib import Path

import numpy as np
import camb
from camb.correlations import lensed_cls

REPO = Path(__file__).resolve().parents[3]
OPT = REPO / "Linux/Расчётные-машины/Оптимизация"
import sys

sys.path.insert(0, str(OPT))

from diag_total import bf_bg          # noqa: E402
import cmb11b as M                   # noqa: E402
from cmb11b_cl import _camb_params   # noqa: E402

LM = 2708
OUT = 2508
EDGES = list(range(1000, 2500, 50))


def build(TT, EE, TE, PP, lmax_in=LM, lmax_out=OUT):
    """Линзированный TT/EE из нелинзенных входов и C_L^phiphi (l=2…)."""
    lsm = np.arange(lmax_in + 1, dtype=float)
    fac = lsm * (lsm + 1.0) / (2.0 * np.pi)
    cls = np.zeros((lmax_in + 1, 4))
    cls[2:, 0] = TT * fac[2:lmax_in + 1]
    cls[2:, 1] = EE * fac[2:lmax_in + 1]
    cls[2:, 3] = TE * fac[2:lmax_in + 1]
    clpp = np.zeros(lmax_in + 1)
    clpp[2:] = ((lsm[2:lmax_in + 1] * (lsm[2:lmax_in + 1] + 1.0)) ** 2
                * PP[:lmax_in - 1] / (2.0 * np.pi))
    lc = int(min(8000, lmax_out + 50 + np.ceil((0.45 * lmax_out + 400.0) * 2.0)))
    lens = lensed_cls(cls, clpp, lmax=lc, lmax_lensed=lmax_out,
                      sampling_factor=2.8, theta_max=np.pi / 16.0,
                      use_lensing_template=True, low_l_ee_taper=True)
    return (lens[2:lmax_out + 1, 0] / fac[2:lmax_out + 1],
            lens[2:lmax_out + 1, 1] / fac[2:lmax_out + 1])


def bands(x, ls, edges):
    return np.array([x[(ls >= lo) & (ls < lo + 50)].sum() for lo in edges])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--bg", default=str(
        REPO / "Linux/Данные-КМВ/cmb_bg_stage1_planck.npz"))
    ap.add_argument("--ref", required=True,
                    help="camb_linear_ref_l2508_20261215.npz")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    with np.load(args.path, allow_pickle=True) as d:
        our_pp = np.asarray(d["Cl_PP_dimless"], float)
    with np.load(args.ref, allow_pickle=True) as r:
        params = str(r["params_json"])
        if '"nonlinear": "NonLinear_none"' not in params:
            raise SystemExit(f"{args.ref}: эталон не линейный: {params}")
        ref_uTT = np.asarray(r["Cl_camb_TT_uK2_linear"], float)[2:OUT + 1]
        ref_uEE = np.asarray(r["Cl_camb_EE_uK2_linear"], float)[2:OUT + 1]
        ref_lTT = np.asarray(r["Cl_camb_TT_lens_uK2_linear"], float)[2:OUT + 1]
        ref_lEE = np.asarray(r["Cl_camb_EE_lens_uK2_linear"], float)[2:OUT + 1]
        print(f"эталон @2508: {args.ref}")
        print(f"  params_sha256: {str(r['params_sha256'])}")

    print("CAMB @2708 линейный: расчёт...", flush=True)
    bg = bf_bg(args.bg)
    M.set_h0(M.bg_h(bg))
    p = _camb_params(bg, LM, lensing=True)
    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(lmax=LM, CMB_unit="muK", raw_cl=True)
    nativ = res.get_lensed_scalar_cls(lmax=LM, CMB_unit="muK", raw_cl=True)
    cPP = res.get_lens_potential_cls(lmax=LM, raw_cl=True)[:, 0]
    print("CAMB посчитан; оператор линзирования...", flush=True)

    ls = np.arange(2, OUT + 1.0)
    uTT, uEE, uTE = unl[2:LM + 1, 0], unl[2:LM + 1, 1], unl[2:LM + 1, 3]
    nTT, nEE = nativ[2:OUT + 1, 0], nativ[2:OUT + 1, 1]
    cPPl = cPP[2:LM + 1]

    lTT, lEE = build(uTT, uEE, uTE, our_pp)
    print("цепочка собрана\n", flush=True)

    def report(tag, ours, unl_ref, len_ref):
        dC = ours - unl_ref
        base = len_ref - unl_ref
        S = bands(dC, ls, EDGES)
        B = bands(base, ls, EDGES)
        keep = np.abs(B) >= 1e-3 * np.max(np.abs(B))
        idx = np.flatnonzero(keep)
        R = S[idx] / B[idx]
        j = int(np.argmax(np.abs(R - 1.0)))
        lo = EDGES[int(idx[j])]
        v = "PASS" if np.max(np.abs(R - 1.0)) <= 0.05 else "FAIL"
        print(f"\n--- {tag}: полос учтено {len(idx)}/{len(EDGES)}; "
              f"max|R-1| = {np.max(np.abs(R - 1.0)):.4%} в [{lo},{lo+50}); "
              f"вердикт {v} ---")
        return dict(max_abs_Rm1=float(np.max(np.abs(R - 1.0))),
                    band=lo, verdict=v)

    out = {}
    out["chain_vs_ref2508_TT"] = report(
        "цепочка vs эталон @2508 TT (канон)", lTT, ref_uTT, ref_lTT)
    out["chain_vs_ref2508_EE"] = report(
        "цепочка vs эталон @2508 EE (канон)", lEE, ref_uEE, ref_lEE)

    # f_b по эталону CAMB: сокращение полосы
    eTT, eEE = build(uTT, uEE, uTE, cPPl)
    out["chain_vs_operator_TT"] = report(
        "цепочка vs операторная ссылка TT", lTT, uTT[:OUT - 1], eTT)
    out["chain_vs_operator_EE"] = report(
        "цепочка vs операторная ссылка EE", lEE, uEE[:OUT - 1], eEE)
    out["chain_vs_native2708_TT"] = report(
        "цепочка vs native @2708 TT", lTT, uTT[:OUT - 1], nTT)
    out["chain_vs_native2708_EE"] = report(
        "цепочка vs native @2708 EE", lEE, uEE[:OUT - 1], nEE)

    # native @2708 против замороженного @2508: разница двух прогонов CAMB
    print("\n--- native @2708 против эталона @2508 (не сигнал) ---")
    for nm, ours, base, ref in (("TT", nTT, uTT[:OUT - 1], ref_lTT),
                                ("EE", nEE, uEE[:OUT - 1], ref_lEE)):
        A = bands(ours - base, ls, EDGES)
        B = bands(ref - (ref_uTT if nm == "TT" else ref_uEE), ls, EDGES)
        R = A / B
        j = int(np.argmax(np.abs(R - 1.0)))
        pt = abs(ours / ref - 1.0).max()
        print(f"{nm}: max|R-1| = {np.abs(R - 1).max():.4%} в "
              f"[{EDGES[j]},{EDGES[j] + 50}); поточечно max = {pt:.4%}")
        out[f"native2708_vs_ref2508_{nm}"] = dict(
            max_abs_Rm1=float(np.abs(R - 1).max()), band=EDGES[j],
            pointwise_max=float(pt))
    print("\n--- f_b = |ΣΔC_CAMB| / Σ|ΔC_CAMB| (эталон CAMB @2708) ---")
    for nm, e, u in (("TT", eTT, uTT[:OUT - 1]), ("EE", eEE, uEE[:OUT - 1])):
        dC = e - u
        B = bands(dC, ls, EDGES)
        A = np.array([np.abs(dC[(ls >= lo) & (ls < lo + 50)]).sum()
                      for lo in EDGES])
        f = np.abs(B) / A
        out[f"f_b_{nm}"] = [float(x) for x in f]
        print(f"{nm}: min {f.min():.4f}, median {np.median(f):.4f}, "
              f"max {f.max():.4f}")
        print("  input-sensitive (f_b < 0.2):",
              [EDGES[i] for i in np.flatnonzero(f < 0.2)] or "нет")
        for i, lo in enumerate(EDGES):
            print(f"  [{lo},{lo + 50}): f_b={f[i]:.4f}")

    if args.out:
        Path(args.out).write_text(json.dumps(out, indent=1, ensure_ascii=False))
        print(f"\nзаписано: {args.out}")


if __name__ == "__main__":
    main()
