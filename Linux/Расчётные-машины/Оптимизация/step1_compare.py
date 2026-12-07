"""Compare C_l from step-1 k-convergence runs.

Usage: python step1_compare.py tag1 tag2 [tag3]
Reads Linux/Данные-КМВ/cmb11b_cl_<tag>.npz (or paths) and prints the
relative change between consecutive grids at l = 200, 500, 800 and the
maximum change over 30-800 and 800-1500.
"""
import sys
import numpy as np


def load(name):
    path = name if name.endswith(".npz") else \
        f"/tmp/opencode/Field-Exhale/Linux/Данные-КМВ/cmb11b_cl_{name}.npz"
    with np.load(path) as d:
        return np.asarray(d["ls"]), np.asarray(d["Cl_uK2"]), path


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    grids = [load(a) for a in sys.argv[1:]]
    for (ls1, c1, p1), (ls2, c2, p2) in zip(grids, grids[1:]):
        if not np.array_equal(ls1, ls2):
            raise SystemExit("l grids differ")
        r = c2 / c1 - 1.0
        print(f"\n{ p1.split('/')[-1] } -> { p2.split('/')[-1] }")
        for ell in (200, 500, 800, 1000, 1500):
            i = ell - 2
            if 0 <= i < len(r):
                print(f"  l={ell:4d}: {r[i]:+8.3%}")
        for lo, hi in [(30, 800), (800, 1500), (30, 1500)]:
            m = (ls1 >= lo) & (ls1 <= hi)
            print(f"  max |dC/C| {lo}-{hi}: {np.max(np.abs(r[m])):.3%}")


if __name__ == "__main__":
    main()
