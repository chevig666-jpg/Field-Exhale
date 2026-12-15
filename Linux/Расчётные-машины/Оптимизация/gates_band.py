"""Ворота G1-G3 и C_L^phiphi по merge-npz (канон 2.11, 2.12, 2.13).

Эталон CAMB по умолчанию берётся живьём (`camb_lensed_ref`), но можно и
обязательно нужно для воспроизводимости передать `--ref` с линейным эталоном
`camb_linear_ref_l2508_20261215.npz` (канон 2.13). Живой вызов остаётся для
сверки: оба пути должны давать одни и те же числа.

    python3 gates_band.py <merge.npz> [--ref <linear_ref.npz>]

G1: max |ΔC_ours − ΔC_CAMB| / C_unl при l >= 500, порог 0,2%.
G2: полосы по 50 мультиполей [1000,1050)…[2450,2500), R_b = ΣΔC_ours/ΣΔC_CAMB,
    полоса учитывается при |S_CAMB| >= 1e-3 max|S_CAMB|, порог 5%.
G3: TE — max|Δours−ΔCAMB| / max|ΔCAMB|, порог 5% (канон 2.11).
"""
import argparse
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
OPT = REPO / "Linux/Расчётные-машины/Оптимизация"
import sys

sys.path.insert(0, str(OPT))

from diag_total import bf_bg          # noqa: E402
import cmb11b as M                   # noqa: E402
from cmb11b_cl import camb_lensed_ref  # noqa: E402


def load_ref(path):
    with np.load(path, allow_pickle=True) as r:
        params = str(r["params_json"])
        if '"nonlinear": "NonLinear_none"' not in params:
            raise SystemExit(f"{path}: эталон не линейный: {params}")
        unl_TT = np.asarray(r["Cl_camb_TT_uK2_linear"], float)
        unl_EE = np.asarray(r["Cl_camb_EE_uK2_linear"], float)
        unl_TE = np.asarray(r["Cl_camb_TE_uK2_linear"], float)
        len_TT = np.asarray(r["Cl_camb_TT_lens_uK2_linear"], float)
        len_EE = np.asarray(r["Cl_camb_EE_lens_uK2_linear"], float)
        len_TE = np.asarray(r["Cl_camb_TE_lens_uK2_linear"], float)
        pp = np.asarray(r["Cl_camb_PP_linear"], float)
        print(f"эталон: {path}")
        print(f"  {params}")
        print(f"  params_sha256: {str(r['params_sha256'])}")
        return unl_TT, unl_EE, unl_TE, len_TT, len_EE, len_TE, pp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--bg", default=str(
        REPO / "Linux/Данные-КМВ/cmb_bg_stage1_planck.npz"))
    ap.add_argument("--ref", default=None)
    args = ap.parse_args()

    with np.load(args.path, allow_pickle=True) as d:
        if "Cl_TT_lens_uK2" not in d.files:
            raise SystemExit(f"{args.path}: это чекпоинт без Cl, ворота не считаются")
        ls = np.asarray(d["ls_lensed"], dtype=int)
        n = len(ls)
        lmax_out = int(d["lmax_lensed"])
        ours_TT = np.asarray(d["Cl_TT_lens_uK2"], float)
        ours_EE = np.asarray(d["Cl_EE_lens_uK2"], float)
        ours_TE = np.asarray(d["Cl_TE_lens_uK2"], float)
        unl_TT = np.asarray(d["Cl_uK2"], float)[:n]
        unl_EE = np.asarray(d["Cl_EE_uK2"], float)[:n]
        unl_TE = np.asarray(d["Cl_TE_uK2"], float)[:n]
        unl_EE_full = np.asarray(d["Cl_EE_uK2"], float)
        camb_u_EE_full = np.asarray(d["Cl_camb_EE_uK2"], float)
        pp = np.asarray(d["Cl_PP_dimless"], float) if "Cl_PP_dimless" in d.files else None

    assert n == lmax_out - 1, (n, lmax_out)

    if args.ref:
        uTT, uEE, uTE, rTT, rEE, rTE, cp = load_ref(args.ref)
    else:
        b = bf_bg(args.bg)
        M.set_h0(M.bg_h(b))
        uTT, uEE, uTE, rTT, rEE, rTE, pp_camb = camb_lensed_ref(lmax_out, b)
        cp = pp_camb
    uTT = uTT[2:lmax_out + 1]
    uEE = uEE[2:lmax_out + 1]
    uTE = uTE[2:lmax_out + 1]
    rTT = rTT[2:lmax_out + 1]
    rEE = rEE[2:lmax_out + 1]
    rTE = rTE[2:lmax_out + 1]

    dTT = ours_TT - unl_TT
    dEE = ours_EE - unl_EE
    dTE = ours_TE - unl_TE
    cTT = rTT - uTT
    cEE = rEE - uEE
    cTE = rTE - uTE

    print(f"файл: {args.path}")
    print(f"l = {ls[0]}…{ls[-1]}, точек {n}, lmax_out = {lmax_out}")

    print("\n--- G1 (приращение, l>=500) ---")
    for name, d, r, u in (("TT", dTT, cTT, uTT), ("EE", dEE, cEE, uEE)):
        m = ls >= 500
        rel = np.abs(d[m] - r[m]) / u[m]
        j = int(np.argmax(rel))
        print(f"{name}: max = {rel[j]:.4%} на l={ls[m][j]} (порог 0,2%)")

    print("\n--- G1 EE: превышения 0,2% ---")
    m = ls >= 500
    rel = np.abs(dEE[m] - cEE[m]) / uEE[m]
    over = ls[m][rel > 2e-3]
    print("первое:", int(over[0]) if len(over) else "нет",
          "всего точек:", len(over))

    print("\n--- G3 (TE) ---")
    print(f"TE: max|Δours−ΔCAMB| / max|ΔCAMB| = "
          f"{np.max(np.abs(dTE - cTE)) / np.max(np.abs(cTE)):.4%}; "
          f"max|Δ| = {np.max(np.abs(dTE - cTE)):.3e} uK^2")

    print("\n--- G2 полосы по 50, l=1000…2500, порог 5% ---")
    edges = list(range(1000, 2500, 50))
    for name, d, r in (("TT", dTT, cTT), ("EE", dEE, cEE)):
        So = np.array([d[(ls >= lo) & (ls < lo + 50)].sum() for lo in edges])
        Sc = np.array([r[(ls >= lo) & (ls < lo + 50)].sum() for lo in edges])
        keep = np.abs(Sc) >= 1e-3 * np.max(np.abs(Sc))
        idx = np.flatnonzero(keep)
        R = So[idx] / Sc[idx]
        j = int(np.argmax(np.abs(R - 1.0)))
        lo = edges[int(idx[j])]
        verdict = "PASS" if np.max(np.abs(R - 1.0)) <= 0.05 else "FAIL"
        print(f"{name}: полос учтено {len(idx)}/{len(edges)}; "
              f"max|R−1| = {np.max(np.abs(R - 1.0)):.4%} "
              f"в [{lo},{lo+50}); вердикт {verdict}")
        for k, i in enumerate(idx):
            print(f"  [{edges[i]},{edges[i]+50}): "
                  f"S_our={So[i]:+.6e} S_camb={Sc[i]:+.6e} R={R[k]:.6f}")

    print("\n--- нелинзенный EE (все l) ---")
    full_ls = np.arange(2, 2 + len(unl_EE_full))
    rel = np.abs(unl_EE_full / camb_u_EE_full - 1.0)
    j = int(np.argmax(rel))
    print(f"max = {rel[j]:.4%} на l={full_ls[j]}")

    print("\n--- C_L^phiphi ours/CAMB ---")
    if pp is not None and cp is not None:
        for L in (2, 100, 300, 500, 800, 1000, 1500, 2000, 2500):
            if L <= len(pp) + 1 and L < len(cp):
                print(f"L={L}: {pp[L-2]/cp[L]:.4f}")


if __name__ == "__main__":
    main()
