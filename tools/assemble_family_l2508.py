#!/usr/bin/env python3
"""Assemble the full l=2508 family checkpoint from two CI batches and fills.

A covers [0, split), B covers [split, rows).  Excluded rows are placeholders
in the CI checkpoint (done=True, zeros); they are either overwritten by a
single-index phone fill or marked done=False and kept at zero.  The result
is the checkpoint the C_l driver finishes with --exclude-index.

    python3 tools/assemble_family_l2508.py \
        --a  Linux/Данные-КМВ/cmb11b_checkpoint_<a_tag>.npz \
        --b  Linux/Данные-КМВ/cmb11b_checkpoint_<b_tag>.npz \
        --fill Linux/Данные-КМВ/cmb11b_checkpoint_<idx_tag>.npz ... \
        --out Linux/Данные-КМВ/cmb11b_checkpoint_family_l2508_20261212.npz
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from pathlib import Path

import numpy as np

META = ("ks", "lmax", "tag", "solver", "n_uniform", "a_tc")
META_OPT = ("a_start",)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load(path: Path):
    with np.load(path) as d:
        missing = [key for key in ("TH", "EH", "done", *META) if key not in d.files]
        if missing:
            raise SystemExit(f"{path}: missing keys {missing}")
        meta = {key: d[key] for key in META}
        for key in META_OPT:
            meta[key] = d[key] if key in d.files else np.array(1e-6)
        return meta, d["TH"], d["EH"], d["done"].astype(bool)


def check_grid(name: str, meta, TH, EH, grid, lmax: int):
    rows = len(grid)
    if TH.shape[0] != rows or EH.shape[0] != rows:
        raise SystemExit(
            f"{name}: TH/EH rows {TH.shape[0]}/{EH.shape[0]} != grid {rows}")
    if TH.shape[1] != lmax - 1 or EH.shape[1] != lmax - 1:
        raise SystemExit(
            f"{name}: l columns {TH.shape[1]}/{EH.shape[1]} != {lmax - 1}")
    if int(meta["lmax"].item()) != lmax:
        raise SystemExit(f"{name}: lmax={meta['lmax'].item()} != {lmax}")
    if not np.array_equal(np.asarray(meta["ks"], float), grid):
        raise SystemExit(f"{name}: ks differs from the grid")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--fill", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    ap.add_argument("--grid", required=True)
    ap.add_argument("--lmax", type=int, default=2508)
    ap.add_argument("--split", type=int, default=1606,
                    help="first row of batch B (default 1606)")
    ap.add_argument("--exclude", nargs="*", type=int, default=[87, 88, 89])
    ap.add_argument("--expect-a-tag", default=None)
    ap.add_argument("--expect-b-tag", default=None)
    ap.add_argument("--expect-fill-indices", nargs="*", type=int, default=None)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    grid = np.load(args.grid).astype(float)
    rows = len(grid)
    if not (0 < args.split < rows):
        raise SystemExit(f"bad split {args.split} for {rows} rows")

    a_path, b_path = Path(args.a), Path(args.b)
    a_meta, a_TH, a_EH, a_done = load(a_path)
    b_meta, b_TH, b_EH, b_done = load(b_path)
    for name, meta, TH, EH in (("A", a_meta, a_TH, a_EH),
                               ("B", b_meta, b_TH, b_EH)):
        check_grid(name, meta, TH, EH, grid, args.lmax)
    if args.expect_a_tag and str(a_meta["tag"].item()) != args.expect_a_tag:
        raise SystemExit(f"A tag {a_meta['tag'].item()!r} != {args.expect_a_tag!r}")
    if args.expect_b_tag and str(b_meta["tag"].item()) != args.expect_b_tag:
        raise SystemExit(f"B tag {b_meta['tag'].item()!r} != {args.expect_b_tag!r}")
    for key in META[3:] + META_OPT:
        if not np.array_equal(a_meta[key], b_meta[key]):
            raise SystemExit(f"A/B {key} differ: {a_meta[key]!r} vs {b_meta[key]!r}")

    # The two batches must be disjoint and cover their own blocks.
    a_block = np.zeros(rows, dtype=bool)
    a_block[:args.split] = True
    b_block = np.zeros(rows, dtype=bool)
    b_block[args.split:] = True
    overlap = a_done & b_done
    if np.any(overlap):
        dT = np.max(np.abs(a_TH[overlap] - b_TH[overlap]))
        dE = np.max(np.abs(a_EH[overlap] - b_EH[overlap]))
        if dT > 1e-12 or dE > 1e-12:
            raise SystemExit(
                f"{int(overlap.sum())} rows in both batches differ "
                f"(max |dT|={dT:.3e}, max |dE|={dE:.3e})")
    for name, done, block in (("A", a_done, a_block), ("B", b_done, b_block)):
        outside = done & ~block
        if np.any(outside):
            raise SystemExit(
                f"{name}: {int(outside.sum())} done rows outside its block, "
                f"first {np.flatnonzero(outside)[:10].tolist()}")
        missing = np.flatnonzero(block & ~done)
        if len(missing):
            raise SystemExit(
                f"{name}: {len(missing)} rows missing in its block, "
                f"first {missing[:10].tolist()}")

    out_TH = np.where(a_done[:, None], a_TH, b_TH).copy()
    out_EH = np.where(a_done[:, None], a_EH, b_EH).copy()
    out_done = a_done | b_done

    filled = []
    fill_meta = []
    for name in args.fill:
        path = Path(name)
        meta, TH, EH, done = load(path)
        check_grid(path.name, meta, TH, EH, grid, args.lmax)
        idx = np.flatnonzero(done)
        if len(idx) != 1:
            raise SystemExit(f"{path}: {len(idx)} done rows, expected 1")
        i = int(idx[0])
        if i in filled:
            raise SystemExit(f"{path}: row {i} already filled")
        if not np.isfinite(TH[i]).all() or not np.isfinite(EH[i]).all():
            raise SystemExit(f"{path}: non-finite TH/EH at row {i}")
        if np.max(np.abs(TH[i])) == 0.0:
            raise SystemExit(f"{path}: zero TH at row {i}")
        out_TH[i] = TH[i]
        out_EH[i] = EH[i]
        out_done[i] = True
        filled.append(i)
        fill_meta.append({"path": str(path), "tag": str(meta["tag"].item()),
                          "index": i, "sha256": sha256(path)})

    if args.expect_fill_indices is not None:
        if sorted(filled) != sorted(args.expect_fill_indices):
            raise SystemExit(
                f"filled {sorted(filled)} != expected "
                f"{sorted(args.expect_fill_indices)}")

    for i in args.exclude:
        if not 0 <= i < rows:
            raise SystemExit(f"excluded index {i} outside the grid")
        if i in filled:
            raise SystemExit(f"excluded index {i} was filled")
        if out_done[i] and np.max(np.abs(out_TH[i])) > 0.0:
            raise SystemExit(
                f"excluded index {i} has numbers; it is not a placeholder")
        out_done[i] = False
        out_TH[i] = 0.0
        out_EH[i] = 0.0

    missing = np.flatnonzero(~out_done)
    if sorted(missing.tolist()) != sorted(args.exclude):
        raise SystemExit(
            f"final holes {missing[:10].tolist()} != excluded {args.exclude}")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    with tmp.open("wb") as stream:
        np.savez(stream, TH=out_TH, EH=out_EH, done=out_done,
                 lmax=a_meta["lmax"], tag=np.array("family_l2508_20261212"),
                 solver=a_meta["solver"], n_uniform=a_meta["n_uniform"],
                 a_tc=a_meta["a_tc"], a_start=a_meta["a_start"], ks=grid)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(tmp, out)

    side = args.json or str(out.with_suffix(".json"))
    payload = {
        "output": str(out),
        "rows": rows,
        "lmax": args.lmax,
        "split": args.split,
        "done": int(out_done.sum()),
        "excluded": sorted(args.exclude),
        "filled_indices": sorted(filled),
        "a": {"path": str(a_path), "tag": str(a_meta["tag"].item()),
              "sha256": sha256(a_path)},
        "b": {"path": str(b_path), "tag": str(b_meta["tag"].item()),
              "sha256": sha256(b_path)},
        "fills": fill_meta,
        "created": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    Path(side).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print(f"assembled: {out} ({int(out_done.sum())} done, "
          f"excluded {sorted(args.exclude)})")
    print(f"sidecar: {side}")


if __name__ == "__main__":
    main()
