"""Planck plik_lite v22: загрузка данных, ковариации и χ².

Инструмент, не вердикт. Проверка сборки: χ² официальной лучшей модели
Планка против этих же данных должен быть ≈ числу бинов.

Формат (проверено по коду `src/cmbonly/plik_cmbonly.f90`):
  cl_cmb_plik_v22.dat   — 613 строк `l_центр  C_l [мкК²]  sigma [мкК²]`;
                          блоки TT 215 (l=30..2508), TE 199, EE 199
                          (l=30..1996).
  c_matrix_plik_v22.dat — Fortran unformatted, один рекорд: 4-байтовый
                          маркер, 613×613 float64, маркер. Хранится
                          ВЕРХНИЙ треугольник, низ нулевой; читать
                          column-major и достраивать симметрию.
  blmin.dat/blmax.dat   — границы окон бинов как смещения от l=30.
  bweight.dat           — веса внутри окон; сумма весов окна = 1.
  Модель: C_l = Dl·2π/(l(l+1)), затем свёртка весами окна.

χ² = dᵀ C⁻¹ d, d = X_data − X_model, калибровка cal=1.
"""
import numpy as np

BASE = ("/root/Field-Exhale/Linux/Первоисточники/planck/likelihood/"
        "plik_lite/plik_lite_v22_TTTEEE.clik/clik/lkl_0/_external/")
N_TT, N_TE, N_EE = 215, 199, 199
PLMIN = 30
PLMAX = 2508


def load():
    dat = np.loadtxt(BASE + "cl_cmb_plik_v22.dat")
    x, sig = dat[:, 1], dat[:, 2]
    raw = open(BASE + "c_matrix_plik_v22.dat", "rb").read()
    a = np.frombuffer(raw, dtype="<f8", count=613 * 613, offset=4)
    m = a.reshape(613, 613, order="F")
    cov = np.triu(m) + np.triu(m, 1).T
    blmin = np.loadtxt(BASE + "blmin.dat")[:N_TT].astype(int)
    blmax = np.loadtxt(BASE + "blmax.dat")[:N_TT].astype(int)
    w = np.loadtxt(BASE + "bweight.dat")[:PLMAX + 1]
    return x, sig, cov, blmin, blmax, w


def bin_cl(cl, blmin, blmax, w):
    """Свернуть C_l (индекс = l) в бины окон [30+blmin, 30+blmax]."""
    out = np.empty(len(blmin))
    for i in range(len(blmin)):
        lo, hi = blmin[i] + PLMIN, blmax[i] + PLMIN
        out[i] = np.nansum(cl[lo:hi + 1] * w[blmin[i]:blmax[i] + 1])
    return out


def dl_to_cl(dl):
    cl = np.full(len(dl), np.nan)
    l = np.arange(len(dl))
    cl[1:] = dl[1:] * 2.0 * np.pi / (l[1:] * (l[1:] + 1.0))
    return cl


def theory_cl(path):
    th = np.loadtxt(path)
    l = th[:, 0].astype(int)
    dl = np.full(PLMAX + 1, np.nan)
    ok = (l >= 0) & (l <= PLMAX)
    dl[l[ok]] = th[ok, 1]
    return dl_to_cl(dl)


def chi2(x, model, cov, n):
    d = x[:n] - model[:n]
    return float(d @ np.linalg.solve(cov[:n, :n], d))


if __name__ == "__main__":
    x, sig, cov, blmin, blmax, w = load()
    print("diag vs sigma^2 max:", float(abs(np.diag(cov) - sig ** 2).max()))
    cl = theory_cl(BASE +
                   "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    model = bin_cl(cl, blmin, blmax, w)
    chi = chi2(x, model, cov, N_TT)
    print("tool check (Planck best fit), TT: chi2=%.2f dof=%d chi2/dof=%.4f"
          % (chi, N_TT, chi / N_TT))
    print("max |pull|:", float(np.abs((x[:N_TT] - model) / sig[:N_TT]).max()))
