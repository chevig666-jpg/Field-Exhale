"""Линейный эталон CAMB для ворот G1-G3: отдельный npz, без перезаписи блоков.

Причина (15.12.2026): `_camb_params` вызывал
`set_for_lmax(..., lens_potential_accuracy=2)` при `nonlinear=None`, а это
включает `set_nonlinear_lensing(True)`. Эталонный `C_L^phiphi` становился
нелинейным (halofit): `T2_nl/T2_lin = 1,0000 / 1,199 / 2,335 / 3,890` при
`k = 0,3 / 0,5 / 1,0 / 2,0`, а `C_L^phiphi` наш/нелин. CAMB падал до 0,61
на `L = 2500`. Наш конвейер линейный, поэтому эталон обязан быть линейным.

Что здесь сохраняется:
  * `C_L^phiphi` (raw, безразмерный) до `--lmax-lensed`;
  * нелинзенные TT/EE/TE/BE? (только TT/EE/TE) до `--lmax-unlensed`;
  * линзенные TT/EE/TE до `--lmax-lensed`;
  * все параметры расчёта и sha256 фона.

`T2` из `get_cmb_transfer_data` здесь намеренно не сохраняется: в CAMB 2.0.5
`Transfer.lmax` не задан, и функция отдаёт только `L = 2…99`; массив с таким
именем был бы обрезанным и вводил бы в заблуждение. `C_L^phiphi` считается
напрямую и хранится целиком.

Запуск:
  python3 camb_linear_ref.py --out ../../Данные-КМВ/camb_linear_ref_l2508_20261215.npz
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import camb
from camb import model

from diag_total import bf_bg
import cmb11b as M
import cmb11b_cl as C


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    linux = Path(__file__).resolve().parents[2]
    ap.add_argument("--bg", default=str(
        linux / "Данные-КМВ/cmb_bg_stage1_planck.npz"))
    ap.add_argument("--lmax-unlensed", type=int, default=2508)
    ap.add_argument("--lmax-lensed", type=int, default=2508)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    bg = bf_bg(args.bg)
    M.set_h0(M.bg_h(bg))

    p = C._camb_params(bg, args.lmax_unlensed, lensing=True)
    # Явная проверка: эталон линейный. Если CAMB поменяет поведение
    # set_for_lmax, это упадёт, а не тихо подменит физику.
    assert p.NonLinear == model.NonLinear_none, p.NonLinear
    # Точный интеграл вместо ЛиMBера там, где он вообще включается.
    p.SourceTerms.limber_phi_lmin = 10 ** 6

    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(
        lmax=args.lmax_unlensed, CMB_unit="muK", raw_cl=True)
    lens = res.get_lensed_scalar_cls(
        lmax=args.lmax_lensed, CMB_unit="muK", raw_cl=True)
    pp = res.get_lens_potential_cls(
        lmax=args.lmax_lensed, raw_cl=True)[:, 0]

    h = float(M.bg_h(bg))
    ombh2 = float(bg.Ob) * h * h
    omch2 = float(bg.Oc) * h * h
    params = dict(
        nonlinear=str(p.NonLinear),
        AccuracyBoost=float(p.Accuracy.AccuracyBoost),
        BessIntBoost=float(p.Accuracy.BessIntBoost),
        limber_phi_lmin=int(p.SourceTerms.limber_phi_lmin),
        lens_potential_accuracy=2,
        lmax_unlensed=args.lmax_unlensed,
        lmax_lensed=args.lmax_lensed,
        H0=100.0 * h, ombh2=ombh2, omch2=omch2,
        tau=float(p.Reion.optical_depth), mnu=0.0, num_massive_neutrinos=0,
        As=C.A_S, ns=C.NS, pivot_scalar=C.K0,
        camb_version=camb.__version__,
        bg_sha256=sha256_file(args.bg),
    )
    params_json = json.dumps(params, sort_keys=True)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        out,
        Cl_camb_PP_linear=pp,
        Cl_camb_TT_uK2_linear=unl[:, 0],
        Cl_camb_EE_uK2_linear=unl[:, 1],
        Cl_camb_TE_uK2_linear=unl[:, 3],
        Cl_camb_TT_lens_uK2_linear=lens[:, 0],
        Cl_camb_EE_lens_uK2_linear=lens[:, 1],
        Cl_camb_TE_lens_uK2_linear=lens[:, 3],
        ls_unlensed=np.arange(args.lmax_unlensed + 1),
        ls_lensed=np.arange(args.lmax_lensed + 1),
        params_json=np.array(params_json),
        params_sha256=np.array(
            hashlib.sha256(params_json.encode()).hexdigest()),
        note=np.array(
            "Линейный эталон CAMB (nonlinear=0). Заменяет поля Cl_camb_* "
            "блока cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214.npz, "
            "посчитанные с NonLinear_lens (halofit). Старый файл не "
            "перезаписан и хранится как документ."),
    )

    print(f"params: {params_json}")
    print(f"PP: {pp.shape}, unlensed: {unl.shape}, lensed: {lens.shape}")
    for L in (2, 100, 300, 500, 1000, 1500, 2000, 2500):
        print(f"  L={L:4d}  C_phi={pp[L]:.6e}  "
              f"EE_unl={unl[L, 1]:.6e}  EE_lens={lens[L, 1]:.6e}")
    print(f"saved: {out}  ({out.stat().st_size} B)")
    print(f"sha256: {sha256_file(out)}")


if __name__ == "__main__":
    main()
