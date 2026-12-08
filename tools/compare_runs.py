"""Compare two CMB run products (npz) from cmb11b_cl.py.

Used for the GitHub shard smoke test: the phone pilot is the reference and
the CI result is the candidate.  The physics and the k grid are the same,
so TH/EH must agree to solver tolerance and C_l must agree even more
tightly because it is an integral.

    python3 tools/compare_runs.py reference.npz candidate.npz

The pass criterion is the normalized RMS difference, not the pointwise
maximum: transfer functions cross zero, so a maximum relative difference
is dominated by numerically irrelevant values near the zeros.
"""
from __future__ import annotations

import argparse
import sys

import numpy as np

BANDS = ((2, 30), (30, 100), (100, 300), (300, 800), (800, 1500))


def band_stats(ref, cand, ls, lo, hi):
    m = (ls >= lo) & (ls <= hi)
    if not np.any(m):
        return None
    a = np.asarray(ref)[..., m]
    b = np.asarray(cand)[..., m]
    rms = float(np.sqrt(np.mean((a - b) ** 2)) /
                np.sqrt(np.mean(a ** 2))) if np.any(a) else 0.0
    scale = np.max(np.abs(a))
    mask = np.abs(a) > 1e-6 * scale if scale else np.zeros_like(a, bool)
    maxrel = float(np.max(np.abs(a[mask] - b[mask]) /
                          np.abs(a[mask]))) if np.any(mask) else 0.0
    return rms, maxrel, int(m.sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reference")
    ap.add_argument("candidate")
    ap.add_argument("--rtol", type=float, default=1e-4,
                    help="normalized RMS tolerance for TH/EH (default 1e-4)")
    ap.add_argument("--cl-rtol", type=float, default=1e-4,
                    help="normalized RMS tolerance for C_l (default 1e-4)")
    ap.add_argument("--max-factor", type=float, default=10.0,
                    help="pointwise max may exceed RMS tolerance by this "
                         "factor (default 10)")
    args = ap.parse_args()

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
            np.arange(2, int(r["lmax"]) + 1)
        ok = True
        for key in ("TH", "EH"):
            if key not in r.files or key not in c.files:
                print(f"FAIL: {key} missing")
                return 1
            if r[key].shape != c[key].shape:
                print(f"FAIL: {key} shape {r[key].shape} vs {c[key].shape}")
                return 1
            print(f"{key}:")
            for lo, hi in BANDS:
                st = band_stats(r[key], c[key], ls, lo, hi)
                if st is None:
                    continue
                rms, mx, n = st
                status = "ok" if rms <= args.rtol and mx <= args.max_factor * args.rtol else "FAIL"
                print(f"  l{lo}-{hi}: rms {rms:.3e} max {mx:.3e} "
                      f"({n} l) {status}")
                ok = ok and status == "ok"

        for key in ("Cl_uK2", "Cl_EE_uK2", "Cl_TE_uK2"):
            if key not in r.files or key not in c.files:
                print(f"note: {key} absent, skipped")
                continue
            print(f"{key}:")
            for lo, hi in BANDS:
                st = band_stats(r[key], c[key], ls, lo, hi)
                if st is None:
                    continue
                rms, mx, n = st
                status = "ok" if rms <= args.cl_rtol and mx <= args.max_factor * args.cl_rtol else "FAIL"
                print(f"  l{lo}-{hi}: rms {rms:.3e} max {mx:.3e} "
                      f"({n} l) {status}")
                ok = ok and status == "ok"

    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
