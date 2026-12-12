"""Проверка разметки plik_lite по всем 613 бинам на официальной модели.

TT: строки 0..214  -> blmin 0..214,   l = 30 + idx.
TE: строки 215..413 -> blmin 215..413, l = 30 + (idx - 2479).
EE: строки 414..612 -> blmin 430..628, l = 30 + (idx - 4958).

Если разметка верна, χ² официальной лучшей модели Планка по всем 613
бинам должен быть ≈ 613 (χ²/dof ≈ 1). Это проверка инструмента.
"""
import numpy as np

BASE = ("/root/Field-Exhale/Linux/Первоисточники/planck/likelihood/"
        "plik_lite/plik_lite_v22_TTTEEE.clik/clik/lkl_0/_external/")
N_TT, N_TE, N_EE = 215, 199, 199
STARTS = {"TT": 0, "TE": 2479, "EE": 4958}
IDX0 = {"TT": 0, "TE": 215, "EE": 430}
L0 = 30


def load():
    dat = np.loadtxt(BASE + "cl_cmb_plik_v22.dat")
    x, sig = dat[:, 1], dat[:, 2]
    raw = open(BASE + "c_matrix_plik_v22.dat", "rb").read()
    a = np.frombuffer(raw, dtype="<f8", count=613 * 613, offset=4)
    m = a.reshape(613, 613, order="F")
    cov = np.triu(m) + np.triu(m, 1).T
    blmin = np.loadtxt(BASE + "blmin.dat").astype(int)
    blmax = np.loadtxt(BASE + "blmax.dat").astype(int)
    w = np.loadtxt(BASE + "bweight.dat")
    return x, sig, cov, blmin, blmax, w


def theory():
    th = np.loadtxt(BASE +
                    "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    l = th[:, 0].astype(int)
    out = {}
    for tag, col in (("TT", 1), ("TE", 2), ("EE", 3)):
        dl = np.full(2509, np.nan)
        ok = (l >= 0) & (l <= 2508)
        dl[l[ok]] = th[ok, col]
        cl = np.full(2509, np.nan)
        ll = np.arange(2509)
        cl[1:] = dl[1:] * 2.0 * np.pi / (ll[1:] * (ll[1:] + 1.0))
        out[tag] = cl
    return out


def bin_block(cl, tag, blmin, blmax, w, n):
    out = np.empty(n)
    base = STARTS[tag]
    for j in range(n):
        i = IDX0[tag] + j
        idx = np.arange(blmin[i], blmax[i] + 1)
        l = L0 + (idx - base)
        out[j] = np.nansum(cl[l] * w[idx])
    return out


def main():
    x, sig, cov, blmin, blmax, w = load()
    th = theory()
    parts = {}
    for tag, n in (("TT", N_TT), ("TE", N_TE), ("EE", N_EE)):
        parts[tag] = bin_block(th[tag], tag, blmin, blmax, w, n)
    model = np.concatenate([parts["TT"], parts["TE"], parts["EE"]])
    d = x - model
    chi = float(d @ np.linalg.solve(cov, d))
    print("full 613: chi2=%.2f dof=%d chi2/dof=%.4f max|pull|=%.2f"
          % (chi, 613, chi / 613, np.abs(d / sig).max()))
    for tag, n in (("TT", N_TT), ("TE", N_TE), ("EE", N_EE)):
        sl = slice(0, n) if tag == "TT" else (
            slice(N_TT, N_TT + N_TE) if tag == "TE" else
            slice(N_TT + N_TE, 613))
        dd = d[sl]
        print("  %s: chi2=%.2f dof=%d rms_pull=%.3f"
              % (tag, float(dd @ np.linalg.solve(cov[sl, sl], dd)), n,
                 float(np.sqrt(np.mean((dd / sig[sl]) ** 2)))))


if __name__ == "__main__":
    main()
