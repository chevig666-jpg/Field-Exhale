#!/usr/bin/env python3
"""Add the k = 0.2-0.3 tail C_l to the released 0-0.2 C_l.

The addition is exact because both spectra were integrated with the same
trapezoid in ln k and share the node k = 0.2 with half weight in each
integral (§1.79-§1.80).  The script re-checks the seam, writes the compact
ls + C_l CSV for git and prints the §1.81 band table.

Usage:
    python3 combine_k03tail.py \
        --old-cl  Linux/Данные-КМВ/cmb11b_cl_stage1_planck_khybrid_lowk_ztc20k_teee.npz \
        --tail-cl Linux/Данные-КМВ/cmb11b_cl_stage1_planck_khybrid_lowk_k03tail_ztc20k.npz \
        --old-checkpoint Linux/Данные-КМВ/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k_teee.npz \
        --tail-checkpoint Linux/Данные-КМВ/cmb11b_checkpoint_stage1_planck_khybrid_lowk_k03tail_ztc20k.npz \
        --out-csv Linux/Данные-КМВ/cmb11b_cl_stage1_planck_khybrid_lowk_k03_ztc20k.csv
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

BANDS = [(30, 1000), (1000, 1199), (1200, 1400), (1400, 1500)]
CAMB = {"TT": "Cl_camb_uK2", "EE": "Cl_camb_EE_uK2", "TE": "Cl_camb_TE_uK2"}


def band_stats(ls: np.ndarray, own: np.ndarray, camb: np.ndarray,
               lo: int, hi: int) -> tuple[int, float, float, float, float, float]:
    s = (ls >= lo) & (ls <= hi)
    a = float(np.sum(own[s] * camb[s]) / np.sum(camb[s] ** 2))
    d = own[s] / camb[s] - 1.0
    rms = float(np.sqrt(np.mean((own[s] - camb[s]) ** 2))
                / np.sqrt(np.mean(camb[s] ** 2)))
    mx = float(np.max(np.abs(own[s] - camb[s])) / np.max(np.abs(camb[s])))
    return int(s.sum()), a, float(np.median(d)), float(np.max(np.abs(d))), rms, mx


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--old-cl", type=Path, required=True)
    p.add_argument("--tail-cl", type=Path, required=True)
    p.add_argument("--old-checkpoint", type=Path, required=True)
    p.add_argument("--tail-checkpoint", type=Path, required=True)
    p.add_argument("--out-csv", type=Path, required=True)
    args = p.parse_args()

    old = np.load(args.old_cl)
    tail = np.load(args.tail_cl)
    old_k = np.load(args.old_checkpoint)
    tail_k = np.load(args.tail_checkpoint)

    ls = old["ls"]
    assert np.array_equal(ls, tail["ls"]), "ls grids differ"
    assert np.allclose(old["Cl_camb_uK2"], tail["Cl_camb_uK2"],
                       rtol=0.0, atol=0.0), "CAMB TT differs"

    seam_tt = float(np.max(np.abs(tail_k["TH"][0] / old_k["TH"][-1] - 1.0)))
    seam_ee = float(np.max(np.abs(tail_k["EH"][0] / old_k["EH"][-1] - 1.0)))
    print(f"seam k = {tail_k['ks'][0]:.12g}: TT {seam_tt:.3e}, EE {seam_ee:.3e}")

    t2 = 2.7255e6 ** 2
    combined = {name: old[f"Cl_{name}_dimless"] + tail[f"Cl_{name}_dimless"]
                for name in ("TT", "EE", "TE")}

    print(f"{'band':>11} {'n':>4} {'A old':>9} {'A new':>9} "
          f"{'med old':>9} {'med new':>9} {'max new':>9} {'rms new':>9}")
    for name in ("TT", "EE", "TE"):
        camb = old[CAMB[name]]
        own = combined[name] * t2
        old_own = old[f"Cl_{name}_dimless"] * t2
        for lo, hi in BANDS:
            n, a_new, med_new, _, rms, mx = band_stats(ls, own, camb, lo, hi)
            _, a_old, med_old, _, _, _ = band_stats(ls, old_own, camb, lo, hi)
            print(f"{name} {lo:4d}-{hi:4d} {n:4d} {a_old:9.6f} {a_new:9.6f} "
                  f"{100*med_old:+8.4f}% {100*med_new:+8.4f}% "
                  f"{100*mx:8.4f}% {100*rms:8.4f}%")

    args.out_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.out_csv.open("w", encoding="utf-8") as f:
        f.write("# CMB 11b stage 1, TT/EE/TE, delta_c = 0, combined k = 0-0.3\n")
        f.write("# tag=stage1_planck_khybrid_lowk_k03_ztc20k; nk=2267; "
                "lmax=1500; kmin=1e-05 Mpc^-1; kmax=0.3 Mpc^-1\n")
        f.write("# A_s=2.1e-9; n_s=0.965; pivot=0.05 Mpc^-1; "
                "T_CMB=2.7255e6 uK; no lensing\n")
        f.write(f"# generated={datetime.now(timezone.utc).isoformat(timespec='seconds')}\n")
        f.write("l,Cl_TT_uK2,Cl_TT_CAMB_uK2,Cl_EE_uK2,Cl_EE_CAMB_uK2,"
                "Cl_TE_uK2,Cl_TE_CAMB_uK2\n")
        for i, ell in enumerate(ls):
            f.write(f"{ell},{combined['TT'][i]*t2:.10e},{old['Cl_camb_uK2'][i]:.10e},"
                    f"{combined['EE'][i]*t2:.10e},{old['Cl_camb_EE_uK2'][i]:.10e},"
                    f"{combined['TE'][i]*t2:.10e},{old['Cl_camb_TE_uK2'][i]:.10e}\n")
    print(f"saved: {args.out_csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
