"""Merge per-shard checkpoints written by cmb11b_cl.py.

Each shard is a full-size npz with the same ks/TH/EH/PH/done layout and the
same tag; only the done mask and the rows of its own block are filled in.
The merge checks that the metadata agree, that no k point was computed
twice with different values, and writes one checkpoint that the driver can
finish (compute C_l) without solving anything again.

    python3 tools/merge_checkpoint_shards.py \
        --output "Linux/Данные-КМВ/cmb11b_checkpoint_<tag>.npz" \
        shard-0.npz shard-1.npz ...
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import numpy as np

META = ("ks", "lmax", "tag", "solver", "n_uniform", "a_tc")
META_OPT = ("a_start", "bg_sha256", "grid_sha256",
            "th_sha256", "proj_sha256", "cmb_sha256",
            "hierarchy_lmax", "hierarchy_factor",
            "projection", "jac_sparse", "excluded", "physical_bg", "driver_sha256")
EXTRA = ("PH", "nfev_tc", "nfev_full", "hierarchy_used")


def load(path: Path):
    with np.load(path) as d:
        missing = [key for key in ("TH", "EH", "PH", "done", *META)
                   if key not in d.files]
        if missing:
            raise SystemExit(f"{path}: missing keys {missing}")
        meta = {key: d[key] for key in META}
        for key in META_OPT:
            meta[key] = d[key] if key in d.files else np.array(
                1e-6 if key == "a_start" else "")
        extra = {key: d[key] for key in EXTRA if key in d.files}
        ks, done, th, eh = d["ks"], d["done"], d["TH"], d["EH"]
        if (ks.ndim != 1 or not ks.size or not np.isfinite(ks).all()
                or (ks <= 0).any() or (np.diff(ks) <= 0).any()):
            raise SystemExit(f"{path}: invalid k grid")
        if done.shape != ks.shape or not np.isin(done, (False, True)).all():
            raise SystemExit(f"{path}: invalid done mask")
        done = done.astype(bool)
        width = int(meta["lmax"]) - 1
        for key, a in dict(TH=th, EH=eh, **extra).items():
            transfer = key in ("TH", "EH", "PH")
            expected = (len(ks), width) if transfer else ks.shape
            if (width < 1 or a.shape != expected or
                    (transfer and a.dtype != np.float64) or
                    not np.isfinite(a[done]).all()):
                raise SystemExit(f"{path}: invalid {key} shape, dtype or values")
        return meta, th, eh, done, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shards", nargs="+")
    ap.add_argument("--output", required=True)
    ap.add_argument("--expect-tag", default=None)
    ap.add_argument("--expect-start", type=int, default=0,
                    help="first row of the expected block (default 0)")
    ap.add_argument("--expect-stop", type=int, default=None,
                    help="stop row of the expected block (default: all rows)")
    ap.add_argument("--allow-incomplete", action="store_true",
                    help="merge a partial block; missing rows stay zero and "
                         "are reported (recovery only)")
    args = ap.parse_args()

    base = None
    out_TH = out_EH = out_done = None
    out_extra = {}
    for name in args.shards:
        path = Path(name)
        meta, TH, EH, done, extra = load(path)
        if (args.expect_tag is not None
                and str(meta["tag"].item()) != args.expect_tag):
            raise SystemExit(
                f"{path}: tag={meta['tag'].item()!r}, expected {args.expect_tag!r}")
        if base is None:
            base = meta
            out_TH = np.zeros_like(TH)
            out_EH = np.zeros_like(EH)
            out_done = np.zeros_like(done)
            out_extra = {key: np.zeros_like(val)
                         for key, val in extra.items()}
        else:
            if set(extra) != set(out_extra):
                raise SystemExit(f"{path}: different row fields")
            for key in META + META_OPT:
                if not np.array_equal(base[key], meta[key]):
                    raise SystemExit(
                        f"{path}: {key} differs from the first shard "
                        f"({meta[key]!r} vs {base[key]!r})")
        overlap = out_done & done
        if np.any(overlap):
            dT = np.max(np.abs(out_TH[overlap] - TH[overlap]))
            dE = np.max(np.abs(out_EH[overlap] - EH[overlap]))
            dP = (np.max(np.abs(out_extra["PH"][overlap] - extra["PH"][overlap]))
                  if "PH" in extra and "PH" in out_extra else 0.0)
            if dT > 1e-12 or dE > 1e-12 or dP > 1e-12:
                raise SystemExit(
                    f"{path}: {int(overlap.sum())} overlapping rows differ "
                    f"(max |dT|={dT:.3e}, |dE|={dE:.3e}, |dP|={dP:.3e})")
        new = done & ~out_done
        out_TH[new] = TH[new]
        out_EH[new] = EH[new]
        for key in out_extra:
            if key in extra:
                out_extra[key][new] = extra[key][new]
        out_done |= done
        print(f"{path.name}: {int(done.sum())} done, "
              f"{int(new.sum())} new, {int(out_done.sum())} total", flush=True)

    if base is None:
        raise SystemExit("no shards")
    rows = len(out_done)
    stop = rows if args.expect_stop is None else args.expect_stop
    start = args.expect_start
    if not (0 <= start < stop <= rows):
        raise SystemExit(
            f"bad expected block: start={start}, stop={stop}, rows={rows}")
    expected = np.zeros(rows, dtype=bool)
    expected[start:stop] = True
    missing = np.flatnonzero(expected & ~out_done)
    if len(missing):
        msg = (f"incomplete block [{start}, {stop}): {len(missing)} rows "
               f"missing, first indices {missing[:10].tolist()}")
        if not args.allow_incomplete:
            raise SystemExit(msg)
        print(f"WARNING recovery: {msg}; missing rows stay zero",
              flush=True)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    arrays = dict(TH=out_TH, EH=out_EH, done=out_done,
                  lmax=base["lmax"], tag=base["tag"], solver=base["solver"],
                  n_uniform=base["n_uniform"], a_tc=base["a_tc"],
                  a_start=base["a_start"], ks=base["ks"],
                  bg_sha256=base["bg_sha256"],
                  grid_sha256=base["grid_sha256"],
                  th_sha256=base["th_sha256"],
                  proj_sha256=base["proj_sha256"],
                  cmb_sha256=base["cmb_sha256"],
                  hierarchy_lmax=base["hierarchy_lmax"],
                  hierarchy_factor=base["hierarchy_factor"],
                  projection=base["projection"],
                  jac_sparse=base["jac_sparse"])
    for key in ("excluded", "physical_bg", "driver_sha256"):
        if base[key].dtype.kind != "U" or base[key].item() != "":
            arrays[key] = base[key]
    arrays.update(out_extra)
    with tmp.open("wb") as stream:
        np.savez(stream, **arrays)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(tmp, out)
    print(f"merged: {out} ({len(out_done)} rows)")


if __name__ == "__main__":
    main()
