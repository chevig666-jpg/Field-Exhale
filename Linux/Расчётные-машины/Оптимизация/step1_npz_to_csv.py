"""Convert a step-1 C_l .npz into a CSV table.

Usage:
    python step1_npz_to_csv.py <tag-or-path.npz> [--out file.csv]

Columns: l, Cl_own_uK2, Cl_CAMB_uK2, ratio, Cl_own_dimless,
Dl_own_uK2, Dl_CAMB_uK2.  The header records the run metadata.
"""
from __future__ import annotations

import argparse
import csv
from datetime import datetime
from pathlib import Path

import numpy as np

RUN = Path(__file__).resolve().parent.parent.parent / "Данные-КМВ"
A_S = 2.1e-9
NS = 0.965
K0 = 0.05
T_CMB_UK = 2.7255e6


def resolve(name: str) -> Path:
    path = Path(name)
    if path.suffix == ".npz" and path.exists():
        return path
    candidate = RUN / f"cmb11b_cl_{name}.npz"
    if candidate.exists():
        return candidate
    raise SystemExit(f"not found: {name}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("npz")
    ap.add_argument("--out")
    ap.add_argument("--tag", help="label for the header (default: from file)")
    args = ap.parse_args()

    src = resolve(args.npz)
    with np.load(src) as data:
        ls = np.asarray(data["ls"], dtype=int)
        cl = np.asarray(data["Cl_uK2"], dtype=float)
        cc = np.asarray(data["Cl_camb_uK2"], dtype=float)
        cld = np.asarray(data["Cl_dimless"], dtype=float)
        ks = np.asarray(data["ks"], dtype=float)
        nk = int(data["nk"])
        lmax = int(data["lmax"])
        extras = ([str(x) for x in data["extras"]]
                  if "extras" in data.files else [])

    if not (len(ls) == len(cl) == len(cc) == len(cld)):
        raise SystemExit("columns have different lengths")
    ratio = cl / cc
    dl_own = ls * (ls + 1) * cl / (2 * np.pi)
    dl_camb = ls * (ls + 1) * cc / (2 * np.pi)

    tag = args.tag or src.stem.removeprefix("cmb11b_cl_")
    out = Path(args.out) if args.out else src.with_suffix(".csv")

    with out.open("w", newline="", encoding="utf-8") as stream:
        w = csv.writer(stream)
        w.writerow(["# CMB 11b stage 1, TT, delta_c = 0"])
        w.writerow([f"# tag={tag}; nk={nk}; lmax={lmax}; "
                    f"kmin={ks[0]:.6g} Mpc^-1; kmax={ks[-1]:.6g} Mpc^-1"])
        if extras:
            w.writerow([f"# merged with: {', '.join(extras)}"])
        w.writerow(["# A_s=2.1e-9; n_s=0.965; pivot=0.05 Mpc^-1; "
                    "T_CMB=2.7255e6 uK; no lensing"])
        w.writerow([f"# generated="
                    f"{datetime.now().astimezone().isoformat(timespec='seconds')}"])
        w.writerow(["l", "Cl_own_uK2", "Cl_CAMB_uK2", "ratio_own_over_CAMB",
                    "Cl_own_dimless", "Dl_own_uK2", "Dl_CAMB_uK2"])
        for i, ell in enumerate(ls):
            w.writerow([int(ell),
                        f"{cl[i]:.10e}", f"{cc[i]:.10e}", f"{ratio[i]:.8f}",
                        f"{cld[i]:.10e}", f"{dl_own[i]:.10e}",
                        f"{dl_camb[i]:.10e}"])

    print(f"wrote {out}; rows={len(ls)}, l={ls[0]}..{ls[-1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
