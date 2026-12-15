"""Диагностика G2 EE: какой вход даёт провал в полосе [2300,2350).

Канон 2.13. Два независимых вопроса:

1. При фиксированном операторе `lensed_cls` и фиксированном `lmax=2708`
   меняем по одному нелинзенному входу (TT/EE/TE) на камбовский.
   Это показывает, что провал даёт именно наш `EE`, а не `C_phiphi`.

2. Вклад хвоста `k > 0,3` в цепочку линзирования: на камбовском `EE`
   считаем `C_phiphi` по базовому блоку и по блоку с хвостом.
   Это показывает, что хвост обязателен и что он не артефакт нашего `EE`.

Запуск (из каталога Оптимизация):
    python3 g2_ee_decomposition.py <merge.npz>

Числа канона 2.13: 6,7365% (все наши / только EE), 0,3584% (только TT
или TE), 3,6023% (хвост) против 14,7688% (без хвоста).
"""
import sys
from pathlib import Path

import numpy as np
import camb

from diag_total import bf_bg
import cmb11b as M
from cmb11b_cl import _camb_params
from camb.correlations import lensed_cls

LM = 2708
OUT = 2508
A_S = 2.1e-9
K0 = 0.05
NS = 0.965


def pp_from(k, ph):
    base = A_S * (k / K0) ** (NS - 1.0)
    return (16.0 * np.pi / 9.0) * np.trapezoid(
        (ph ** 2) * base[:, None], x=np.log(k), axis=0)


def build(TT, EE, TE, PP, cTT, cTE, fac, lsm):
    cls = np.zeros((LM + 1, 4))
    cls[2:, 0] = TT * fac[2:]
    cls[2:, 1] = EE * fac[2:]
    cls[2:, 3] = TE * fac[2:]
    clpp = np.zeros(LM + 1)
    clpp[2:] = (lsm[2:] * (lsm[2:] + 1.0)) ** 2 * PP / (2.0 * np.pi)
    lc = int(min(8000, OUT + 50 + np.ceil((0.45 * OUT + 400.0) * 2.0)))
    lens = lensed_cls(cls, clpp, lmax=lc, lmax_lensed=OUT,
                      sampling_factor=2.8, theta_max=np.pi / 16.0,
                      use_lensing_template=True, low_l_ee_taper=True)
    return lens[2:OUT + 1, 1] / fac[2:OUT + 1]


def band_sums(x, ls, edges):
    return np.array([x[(ls >= lo) & (ls < lo + 50)].sum() for lo in edges])


def main():
    path = sys.argv[1]
    bg_path = (sys.argv[2] if len(sys.argv) > 2 else
               str(Path(__file__).resolve().parents[3]
                   / "Linux/Данные-КМВ/cmb_bg_stage1_planck.npz"))
    d = np.load(path, allow_pickle=True)
    oTT = np.asarray(d["Cl_uK2"], float)
    oEE = np.asarray(d["Cl_EE_uK2"], float)
    oTE = np.asarray(d["Cl_TE_uK2"], float)
    oPP = np.asarray(d["Cl_PP_dimless"], float)
    PH = np.asarray(d["PH"], float)
    ks = np.asarray(d["ks"], float)
    PHt = np.asarray(d["PH_tail"], float)
    kst = np.asarray(d["ks_tail"], float)
    pp_base = pp_from(ks, PH)
    pp_full = pp_from(np.concatenate([ks, kst]), np.vstack([PH, PHt]))

    bg = bf_bg(bg_path)
    M.set_h0(M.bg_h(bg))
    p = _camb_params(bg, LM, lensing=True)
    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(lmax=LM, CMB_unit="muK", raw_cl=True)
    cTT, cEE, cTE = unl[2:LM + 1, 0], unl[2:LM + 1, 1], unl[2:LM + 1, 3]
    cPP = res.get_lens_potential_cls(lmax=LM, raw_cl=True)[:, 0]
    nat = res.get_lensed_scalar_cls(lmax=OUT, CMB_unit="muK", raw_cl=True)[:, 1]

    lsm = np.arange(LM + 1, dtype=float)
    fac = lsm * (lsm + 1.0) / (2.0 * np.pi)
    ls = np.arange(2, OUT + 1.0)
    edges = np.array(list(range(1000, 2500, 50)))

    ref = build(cTT, cEE, cTE, cPP[2:LM + 1], cTT, cTE, fac, lsm) - cEE[:OUT - 1]
    Sc = band_sums(ref, ls, edges)
    keep = np.abs(Sc) >= 1e-3 * np.max(np.abs(Sc))
    e = edges[keep]
    i23 = list(e).index(2300) if 2300 in list(e) else None

    print(f"файл: {path}")
    print(f"полос учтено {len(e)}/{len(edges)}; "
          f"|S|/Σ|ΔC| в [2300,2350) = "
          f"{abs(Sc[i23]) / np.abs(ref[(ls >= 2300) & (ls < 2350)]).sum():.4f}")

    print("\n--- 1. Подмена входов, оператор один, эталон CAMB ---")
    cases = [
        ("все наши", oTT, oEE, oTE),
        ("только TT наш", oTT, cEE, cTE),
        ("только EE наш", cTT, oEE, cTE),
        ("только TE наш", cTT, cEE, oTE),
        ("все CAMB (наш C_phiphi)", cTT, cEE, cTE),
    ]
    for name, TT, EE, TE in cases:
        dE = build(TT, EE, TE, oPP, cTT, cTE, fac, lsm) - EE[:OUT - 1]
        So = band_sums(dE, ls, edges)
        R = So[keep] / Sc[keep]
        j = int(np.argmax(np.abs(R - 1)))
        print(f"  {name:26s} max|R−1| = {np.abs(R - 1).max():8.4%} "
              f"в [{e[j]},{e[j] + 50})  R[2300) = {R[i23]:.6f}"
              if i23 is not None else "")

    print("\n--- 2. Вклад хвоста, камбовский EE, эталон — нативный CAMB ---")
    Sn = band_sums(nat[2:OUT + 1] - cEE[:OUT - 1], ls, edges)
    keepn = np.abs(Sn) >= 1e-3 * np.max(np.abs(Sn))
    en = edges[keepn]
    i23n = list(en).index(2300) if 2300 in list(en) else None
    for name, PP in (("без хвоста, k<=0.3", pp_base),
                     ("с хвостом, k<=2.524", pp_full)):
        dE = build(cTT, cEE, cTE, PP, cTT, cTE, fac, lsm) - cEE[:OUT - 1]
        So = band_sums(dE, ls, edges)
        R = So[keepn] / Sn[keepn]
        j = int(np.argmax(np.abs(R - 1)))
        print(f"  {name:22s} max|R−1| = {np.abs(R - 1).max():8.4%} "
              f"в [{en[j]},{en[j] + 50})  R[2300) = {R[i23n]:.6f}"
              if i23n is not None else "")
    print(f"\n  хвост несёт {1 - pp_base[2498] / pp_full[2498]:.1%} "
          f"C_phiphi на L=2500 (pp_base/pp_full = "
          f"{pp_base[2498] / pp_full[2498]:.4f})")


if __name__ == "__main__":
    main()
