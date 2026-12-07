#!/usr/bin/env python3
"""Band-by-band comparison of two C_l spectra under the §1.70 convention.

Leg 1 (the verdict):   Δ_l = (C_l(old) − C_l(new)) / C_l(old) · 100%
                       positive = the new spectrum is lower.
Leg 2 (diagnostic):    δ_l = (C_l(new) − C_l(CAMB)) / C_l(CAMB) · 100%
                       positive = the new spectrum is above CAMB;
                       the sign of δ is NOT comparable with that of Δ.

Bands and thresholds are fixed by canon §1.58; the 1400–1500 edge is
printed but not interpreted.  For every band the script prints n, the
median, max|·| and MAD = median(|x − median|).  It reads the npz files
and never writes anything.

    python3 tools/compare_cl.py
    python3 tools/compare_cl.py OLD NEW
    python3 tools/compare_cl.py OLD NEW --json
    python3 tools/compare_cl.py OLD NEW --camb CAMB.npz

No verdict is produced: the numbers go into the canon first, the A–E
verdict is issued by the operator.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OLD = ROOT / "Linux/Данные-КМВ/old_cl.npz"
DEFAULT_NEW = (
    ROOT
    / "Linux/Данные-КМВ/cmb11b_cl_stage1_planck_khybrid_lowk_ztc20k.npz"
)

# name, lo (inclusive), hi (exclusive), interpreted
BANDS = [
    ("30–800", 30, 800, True),
    ("800–1200", 800, 1200, True),
    ("1200–1400", 1200, 1400, True),
    ("1400–1500", 1400, 1500, False),
]

LEGEND = """\
§1.58 в записи §1.70: A = Δ +0,8…+1,0% в 1200–1400 при заметно меньшем
в 800–1200; B = |Δ| ≈ 1% во всех полосах; C = |Δ| < 0,3% в 1200–1400;
D = Δ < 0 или знакопеременность/пятна; E = ни один исход не подошёл.
Край 1400–1500 печатается, но не интерпретируется.
Вердикт выносит оператор; скрипт его не ставит."""


def md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load(path: Path, label: str) -> dict:
    if not path.exists():
        sys.exit(f"{label}: файла нет: {path}")
    data = np.load(path)
    missing = [key for key in ("ls", "Cl_uK2") if key not in data.files]
    if missing:
        sys.exit(f"{label}: в {path.name} нет ключей {', '.join(missing)}")
    return data


def stats(values: np.ndarray, mask: np.ndarray) -> dict:
    x = values[mask]
    median = float(np.median(x))
    return {
        "n": int(x.size),
        "median": median,
        "max_abs": float(np.max(np.abs(x))),
        "mad": float(np.median(np.abs(x - median))),
    }


def pct(value: float, signed: bool) -> str:
    text = f"{value:+.3f}" if signed else f"{value:.3f}"
    return text.replace(".", ",")


def provenance(old: dict, new: dict, old_path: Path, new_path: Path) -> dict:
    ks_old, ks_new = np.asarray(old["ks"]), np.asarray(new["ks"])
    if ks_old.shape != ks_new.shape:
        sys.exit(f"сетки разные: ks {ks_old.shape[0]} и {ks_new.shape[0]}")
    ks_diff = float(np.max(np.abs(ks_old - ks_new)))
    if ks_diff > 1e-12:
        sys.exit(f"сетки разные: max|Δk| = {ks_diff:.3e}")

    ls_old, ls_new = np.asarray(old["ls"]), np.asarray(new["ls"])
    if ls_old.shape != ls_new.shape or not np.array_equal(ls_old, ls_new):
        sys.exit("мультиполи разные: ls не совпадают")

    a_tc = None
    checkpoint = None
    name = new_path.name
    if name.startswith("cmb11b_cl_"):
        checkpoint = new_path.with_name(
            name.replace("cmb11b_cl_", "cmb11b_checkpoint_", 1)
        )
    if checkpoint is not None and checkpoint.exists():
        ckpt = np.load(checkpoint)
        if "a_tc" in ckpt.files:
            a_tc = float(np.asarray(ckpt["a_tc"]).ravel()[0])

    return {
        "ks_common": int(ks_old.size),
        "ks_max_abs_diff": ks_diff,
        "ls_common": int(ls_old.size),
        "ls_min": int(ls_old.min()),
        "ls_max": int(ls_old.max()),
        "a_tc": a_tc,
    }


def describe(path: Path, data: dict) -> str:
    main = str(data["main"]) if "main" in data.files else "—"
    nk = int(data["nk"]) if "nk" in data.files else "—"
    lmax = int(data["lmax"]) if "lmax" in data.files else "—"
    return (
        f"  {path}\n"
        f"  md5 {md5(path)} · main {main} · nk {nk} · lmax {lmax}"
    )


def table(title: str, values: dict, old: np.ndarray, new: np.ndarray) -> None:
    print(f"\n{title}")
    print(f"{'полоса':<12}{'n':>5}{'медиана, %':>13}{'max|·|, %':>11}{'MAD, %':>9}")
    for name, lo, hi, interpreted in BANDS:
        mask = (old >= lo) & (old < hi)
        row = values[name]
        mark = "" if interpreted else "  (край, не интерпретируется)"
        print(
            f"{name:<12}{row['n']:>5}"
            f"{pct(row['median'], True):>13}"
            f"{pct(row['max_abs'], False):>11}"
            f"{pct(row['mad'], False):>9}{mark}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Сравнение двух C_l по полосам §1.58 в записи §1.70."
    )
    parser.add_argument("old", nargs="?", type=Path, default=DEFAULT_OLD)
    parser.add_argument("new", nargs="?", type=Path, default=DEFAULT_NEW)
    parser.add_argument("--camb", type=Path, default=None,
                        help="npz с Cl_camb_uK2, если его нет в new/old")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    old = load(args.old, "old")
    new = load(args.new, "new")

    camb = None
    for source, label in ((new, "new"), (old, "old")):
        if "Cl_camb_uK2" in source.files:
            camb = np.asarray(source["Cl_camb_uK2"], dtype=float)
            break
    if camb is None and args.camb is not None:
        if not args.camb.exists():
            sys.exit(f"--camb: файла нет: {args.camb}")
        external = np.load(args.camb)
        if "Cl_camb_uK2" not in external.files:
            sys.exit(f"--camb: в {args.camb.name} нет ключа Cl_camb_uK2")
        camb = np.asarray(external["Cl_camb_uK2"], dtype=float)
    if camb is None:
        sys.exit("нет Cl_camb_uK2 ни в new, ни в old; укажи --camb")

    ls = np.asarray(new["ls"], dtype=float)
    cl_old = np.asarray(old["Cl_uK2"], dtype=float)
    cl_new = np.asarray(new["Cl_uK2"], dtype=float)
    if not (ls.size == cl_old.size == cl_new.size == camb.size):
        sys.exit("размеры ls/Cl/Cl_camb не совпадают")
    if np.any(cl_old <= 0) or np.any(cl_new <= 0) or np.any(camb <= 0):
        sys.exit("в спектрах есть неположительные C_l — проценты не определены")

    delta = (cl_old - cl_new) / cl_old * 100.0
    delta_camb = (cl_new - camb) / camb * 100.0

    prov = provenance(old, new, args.old, args.new)
    leg1 = {name: stats(delta, (ls >= lo) & (ls < hi))
            for name, lo, hi, _ in BANDS}
    leg2 = {name: stats(delta_camb, (ls >= lo) & (ls < hi))
            for name, lo, hi, _ in BANDS}

    if args.json:
        payload = {
            "generated": datetime.now().isoformat(timespec="seconds"),
            "old": {"path": str(args.old), "md5": md5(args.old)},
            "new": {"path": str(args.new), "md5": md5(args.new)},
            "provenance": prov,
            "delta": leg1,
            "delta_camb": leg2,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print("old")
    print(describe(args.old, old))
    print("new")
    print(describe(args.new, new))
    print(
        f"\nпровенанс: ks совпадают ({prov['ks_common']} точек, "
        f"max|Δk| = {prov['ks_max_abs_diff']:.1e}); "
        f"ls {prov['ls_min']}…{prov['ls_max']} "
        f"({prov['ls_common']} точек); "
        f"a_tc = {prov['a_tc'] if prov['a_tc'] is not None else '—'}"
    )

    table(
        "нога 1: Δ = (old − new)/old · 100%  (положительное — новый ниже)",
        leg1, ls, cl_old,
    )
    table(
        "нога 2: δ = (new − CAMB)/CAMB · 100%  (положительное — новый выше CAMB)",
        leg2, ls, cl_old,
    )
    print(f"\n{LEGEND}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
