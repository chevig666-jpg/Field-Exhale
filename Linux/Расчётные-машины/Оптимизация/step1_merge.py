"""Append separately computed low-k blocks to a step-1 C_l run.

The k points are static: Theta_l(k) depends only on k, not on the grid, so a
block calculated in its own run can be concatenated to the main run at C_l
integration time.  Boundary points shared by both runs are kept once and must
agree bit-for-bit (same code, background and lmax).

Usage:
    python step1_merge.py --out <file.npz> MAIN_TAG LOW_TAG [LOW_TAG ...]
    python step1_merge.py --out <file.npz> main.npz low.npz --sync

Tags resolve to Linux/Данные-КМВ/cmb11b_cl_<tag>.npz; paths ending in .npz are
used as-is.  The main run defines lmax and supplies the CAMB reference column.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np

RUN = Path(__file__).resolve().parent.parent.parent / "Данные-КМВ"
A_S = 2.1e-9
NS = 0.965
K0 = 0.05
T_CMB_UK = 2.7255e6
PHONE_DATA = "Linux/Данные-КМВ"
PHONE_LOGS = "Linux/Чекпоинт"


def resolve(name: str) -> Path:
    path = Path(name)
    if path.suffix == ".npz" and path.exists():
        return path
    candidate = RUN / f"cmb11b_cl_{name}.npz"
    if candidate.exists():
        return candidate
    raise SystemExit(f"not found: {name}")


def load(path: Path) -> dict:
    with np.load(path) as data:
        return {
            "ks": np.asarray(data["ks"], dtype=float),
            "TH": np.asarray(data["TH"], dtype=float),
            "Cl_camb_uK2": np.asarray(data["Cl_camb_uK2"], dtype=float),
            "lmax": int(data["lmax"]),
        }


def integrate(ks: np.ndarray, TH: np.ndarray):
    integrand = TH**2 * (ks / K0)[:, None] ** (NS - 1.0)
    cl_dimless = (16.0 * np.pi / 9.0) * A_S * np.trapezoid(
        integrand, x=np.log(ks), axis=0)
    return cl_dimless, cl_dimless * T_CMB_UK**2


def check_dup(base_k, base_th, extra_k, extra_th, source: str):
    dup = np.isclose(extra_k[:, None], base_k[None, :], rtol=1e-12).any(axis=1)
    for j in np.flatnonzero(dup):
        i = int(np.argmin(np.abs(base_k - extra_k[j])))
        if not np.allclose(extra_th[j], base_th[i], rtol=1e-9, atol=1e-15):
            rel = np.max(np.abs(extra_th[j] - base_th[i])
                         / np.maximum(np.abs(base_th[i]), 1e-30))
            raise SystemExit(
                f"{source}: k={extra_k[j]:.12g} is in both grids but Theta_l "
                f"differs (max rel {rel:.3e}); refusing to mix runs made with "
                "different code, background or lmax")
    return dup


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("main", help="main run tag or .npz path")
    ap.add_argument("extras", nargs="+", help="low-k run tags or .npz paths")
    ap.add_argument("--out", required=True, help="output .npz")
    ap.add_argument("--sync", action="store_true",
                    help="upload the result to the phone (both folders)")
    args = ap.parse_args()

    base = load(resolve(args.main))
    lmax = base["lmax"]
    if base["TH"].shape != (len(base["ks"]), lmax - 1):
        raise SystemExit("main: unexpected TH shape")
    if not np.all(np.diff(base["ks"]) > 0):
        raise SystemExit("main: ks are not strictly increasing")

    ks = base["ks"].copy()
    TH = base["TH"].copy()
    for name in args.extras:
        path = resolve(name)
        extra = load(path)
        if extra["lmax"] != lmax:
            raise SystemExit(
                f"{path}: lmax={extra['lmax']} != {lmax}")
        if extra["TH"].shape != (len(extra["ks"]), lmax - 1):
            raise SystemExit(f"{path}: unexpected TH shape")
        if not np.all(np.diff(extra["ks"]) > 0):
            raise SystemExit(f"{path}: ks are not strictly increasing")
        dup = check_dup(ks, TH, extra["ks"], extra["TH"], str(path))
        ks = np.concatenate([ks, extra["ks"][~dup]])
        TH = np.concatenate([TH, extra["TH"][~dup]])
        print(f"appended {np.count_nonzero(~dup)} points from {path.name} "
              f"(dropped {np.count_nonzero(dup)} boundary duplicates)")

    order = np.argsort(ks)
    ks, TH = ks[order], TH[order]
    if not np.all(np.diff(ks) > 0):
        raise SystemExit("merged ks are not strictly increasing")

    cl_main_dimless, cl_main = integrate(base["ks"], base["TH"])
    cl_dimless, cl_uK2 = integrate(ks, TH)
    camb = base["Cl_camb_uK2"]
    ls = np.arange(2, lmax + 1)

    print(f"\nmain: {len(base['ks'])} points; merged: {len(ks)} points; "
          f"lmax={lmax}")
    print(" l    C_l main [uK^2]   C_l merged [uK^2]   change")
    for ell in (2, 3, 5, 10, 20, 30, 50, 100, 200, 500, 800, 1500):
        if ell > lmax:
            continue
        i = ell - 2
        change = cl_uK2[i] / cl_main[i] - 1.0
        print(f"{ell:4d} {cl_main[i]:18.6e} {cl_uK2[i]:19.6e} "
              f"{change:+9.2%}")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    temp = out.with_name(out.name + ".tmp")
    with temp.open("wb") as stream:
        np.savez(
            stream,
            ks=ks,
            TH=TH,
            Cl_dimless=cl_dimless,
            Cl_uK2=cl_uK2,
            Cl_camb_uK2=camb,
            ls=ls,
            nk=np.array(len(ks)),
            lmax=np.array(lmax),
            main=np.array(args.main),
            extras=np.array(args.extras),
        )
        stream.flush()
    temp.replace(out)
    print(f"\nsaved: {out}")

    if args.sync:
        for folder in (PHONE_DATA, PHONE_LOGS):
            subprocess.run(["omalauncher", "put", str(out), folder],
                           check=True, stdout=subprocess.DEVNULL)
        print("uploaded to phone:", PHONE_DATA, "and", PHONE_LOGS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
