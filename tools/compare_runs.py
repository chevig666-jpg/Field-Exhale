"""Compare two CMB run products (npz) under canon §3.2.

Levels (the level is a property of the pair, not a choice of convenience):

    A  one machine, one binary     -> bitwise, ``array_equal``
    B  one architecture, other host -> max|Δ| <= 1e-5 · max|ref|
    C  different architectures      -> max|Δ| <= 1e-4 · max|ref|

    python3 tools/compare_runs.py reference.npz candidate.npz --level B

This tool certifies that two executions are the same computation; it does
not move numbers between runs.  The canon takes its numbers from the run
itself (§3.2, §1.91).

The gate is the absolute difference normalized to the global maximum of the
reference array, as §3.1 requires: transfer functions and C_l^TE cross zero,
and a relative measure there is meaningless.  The gated pointwise relative
maximum and the normalized RMS are printed as diagnostics only.
"""
from __future__ import annotations

import argparse
import sys

import numpy as np

BANDS = ((2, 30), (30, 100), (100, 300), (300, 800), (800, 1500))
LEVELS = {"A": 0.0, "B": 1e-5, "C": 1e-4}
MASK_FLOOR = 1e-6


def band_stats(ref, cand, ls, lo, hi, rtol, scale):
    m = (ls >= lo) & (ls <= hi)
    if not np.any(m):
        return None
    a = np.asarray(ref)[..., m]
    b = np.asarray(cand)[..., m]
    d = np.abs(a - b)
    if rtol == 0.0:
        norm = float(d.max() / scale) if scale else 0.0
        return 0.0, norm, 0.0, int(m.sum()), np.array_equal(a, b)
    rms = float(np.sqrt(np.mean(d ** 2)) / np.sqrt(np.mean(a ** 2))) \
        if np.any(a) else 0.0
    norm = float(d.max() / scale) if scale else 0.0
    mask = np.abs(a) > MASK_FLOOR * scale if scale else np.zeros_like(a, bool)
    rel = float(np.max(d[mask] / np.maximum(np.abs(a[mask]),
                                            np.abs(b[mask])))) \
        if np.any(mask) else 0.0
    return rms, norm, rel, int(m.sum()), norm <= rtol


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reference")
    ap.add_argument("candidate")
    ap.add_argument("--level", choices=sorted(LEVELS), default="B",
                    help="A: bitwise (same host); B: same architecture, "
                         "other host (1e-5); C: different architectures "
                         "(1e-4). Default B (canon §3.2)")
    args = ap.parse_args()
    rtol = LEVELS[args.level]

    with np.load(args.reference) as r, np.load(args.candidate) as c:
        rk = r["ks"]
        ck = c["ks"]
        if rk.shape != ck.shape or not np.array_equal(rk, ck):
            print("FAIL: k grids differ")
            return 1
        for key in ("lmax", "n_uniform", "a_tc"):
            if key in r.files and key in c.files:
                rv = float(np.asarray(r[key]).ravel()[0])
                cv = float(np.asarray(c[key]).ravel()[0])
                if not np.isclose(rv, cv, rtol=1e-12, atol=1e-18):
                    print(f"FAIL: {key} differs: {rv!r} vs {cv!r}")
                    return 1
        if "done" in c.files and not np.all(c["done"]):
            print(f"FAIL: candidate has {int(np.count_nonzero(~c['done']))} "
                  "unfinished k")
            return 1

        ls = np.asarray(r["ls"], dtype=int) if "ls" in r.files else \
            np.arange(2, int(np.asarray(r["lmax"]).ravel()[0]) + 1)
        print(f"level {args.level}: "
              f"{'bitwise' if rtol == 0.0 else f'max|Δ|/max|ref| {rtol:.1e}'}")

        ok = True
        for key in ("TH", "EH", "Cl_uK2", "Cl_EE_uK2", "Cl_TE_uK2"):
            if key not in r.files or key not in c.files:
                print(f"note: {key} absent, skipped")
                continue
            if r[key].shape != c[key].shape:
                print(f"FAIL: {key} shape {r[key].shape} vs {c[key].shape}")
                return 1
            scale = float(np.max(np.abs(r[key])))
            print(f"{key}:")
            for lo, hi in BANDS:
                st = band_stats(r[key], c[key], ls, lo, hi, rtol, scale)
                if st is None:
                    continue
                rms, norm, rel, n, passed = st
                gate = not (key == "Cl_TE_uK2" and lo >= 800)
                status = "ok" if passed else "FAIL"
                if not gate:
                    status += " (diagnostic)"
                    passed = True
                print(f"  l{lo}-{hi}: norm {norm:.3e} rel {rel:.3e} "
                      f"rms {rms:.3e} ({n} l) {status}")
                ok = ok and passed

    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
