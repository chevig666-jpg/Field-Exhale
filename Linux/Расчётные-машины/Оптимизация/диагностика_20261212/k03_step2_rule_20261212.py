import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work_20261212")

n10 = np.load(os.path.join(WORK, "k03_step1_n10.npz"))
n20 = np.load(os.path.join(WORK, "k03_step1_n20.npz"))


def aloc(a, l, half_lo=14, half_hi=10):
    i0 = max(0, (l - half_lo) - 2)
    i1 = min(len(a), (l + half_hi) - 2 + 1)
    return float(np.max(np.abs(a[i0:i1])))


def report(name, a, b, bands):
    ls = np.arange(2, len(a) + 2)
    print("== %s" % name, flush=True)
    for lo, hi in bands:
        m = (ls >= lo) & (ls <= hi)
        idx = np.flatnonzero(m)
        A = float(np.max(np.abs(a[m])))
        absd = np.abs(b[m] - a[m])
        rel = np.abs(b[m] / a[m] - 1.0)
        j_abs = int(np.argmax(absd))
        l_abs = int(ls[idx[j_abs]])
        zero = np.array([abs(a[int(l) - 2]) < 1e-3 * aloc(a, int(l))
                         for l in ls[idx]])
        nz = ~zero
        j_nz = int(np.argmax(np.where(nz, absd, -1.0)))
        l_nz = int(ls[idx[j_nz]])
        rows_abs = sorted(
            [(int(ls[idx[j]]), float(absd[j] / A), float(rel[j]),
              float(abs(a[int(ls[idx[j]]) - 2]) / aloc(a, int(ls[idx[j]]))))
             for j in range(len(idx))], key=lambda r: -r[1])[:5]
        print(" band %d-%d: n=%d zeros=%d" % (lo, hi, len(idx), int(zero.sum())), flush=True)
        print("   worst abs/A %.3e at l=%d  rel %.3e  f/A_loc %.2e  %s"
              % (absd[j_abs] / A, l_abs, rel[j_abs],
                 abs(a[l_abs - 2]) / aloc(a, l_abs),
                 "ZERO" if abs(a[l_abs - 2]) < 1e-3 * aloc(a, l_abs) else "nonzero"),
              flush=True)
        print("   worst nonzero rel %.3e at l=%d  abs/A %.3e  f/A_loc %.2e"
              % (rel[j_nz], l_nz, absd[j_nz] / A,
                 abs(a[l_nz - 2]) / aloc(a, l_nz)), flush=True)
        print("   top-5 by abs/A: %s"
              % [(r[0], "%.2e" % r[1], "%.2e" % r[2], "%.1e" % r[3],
                  "Z" if r[3] < 1e-3 else "n") for r in rows_abs], flush=True)


report("TH", n10["th"], n20["th"], [(30, 500), (501, 1500)])
report("EH", n10["eh"], n20["eh"], [(30, 500), (501, 1500)])
