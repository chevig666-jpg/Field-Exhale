"""C: собственная проекция Φ_W = (Φ+Ψ)/2 → Δ_φ(k,L) и C_L^φφ.

Независимая реализация C (без вызовов weyl_l_uniform/weyl_from_profile/
theta_l_uniform из cmb11b.py).  Формула:

    Δ_φ(k,L) = -2 ∫_0^{χ_rec} dχ (χ_rec - χ)/(χ_rec χ) Φ_W(k,χ) j_L(k χ),

χ = η0 - η в единицах H0^-1, χ_rec — расстояние до максимума функции
видимости g.  Сетка по χ: логарифмическая вблизи 0 (ядро ~1/χ) и
равномерная до χ_rec; шаг на стыке согласован.  Для высоких L —
диагностическая Limber-проверка:

    Δ_φ^Limber(k,L) = sqrt(π/(2L+1)) (1/k) f((L+1/2)/k),
    f(χ) = -2 (χ_rec - χ)/(χ_rec χ) Φ_W(χ).

Примордиальный вес и нормировка C_L^φφ те же, что в пререгистрации C:
A_s = 2.1e-9, ns = 0.965, k0 = 0.05, C_L^φφ = (16π/9) A_s ∫ PH²
(k/k0)^(ns-1) dln k.

Численная реализация Bessel-преобразования: восходящая рекуррентность
j_{l+1} = (2l+1)/x j_l - j_{l-1} при x > l; около точки поворота
|x-l| <~ 10 l^(1/3) — прямое spherical_jn; ниже — J_{l+1/2} с явной нормировкой.  Это собственная реализация C; точность против прямого
spherical_jn проверяется в c_validate.py.
"""
from __future__ import annotations

import math
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import spherical_jn, jv

A_S = 2.1e-9
NS = 0.965
K0 = 0.05


def _profile_spline(chi, phi_w, chi_rec):
    chi_s = np.asarray(chi, dtype=float)
    phi_s = np.asarray(phi_w, dtype=float)
    order = np.argsort(chi_s)
    chi_s = chi_s[order]
    phi_s = phi_s[order]
    chi_lo = float(chi_s[0])
    keep = (chi_s >= chi_lo) & (chi_s <= chi_rec)
    if keep.sum() < 4:
        raise RuntimeError("проекция C: слишком мало узлов Φ_W внутри χ_rec")
    return CubicSpline(chi_s[keep], phi_s[keep]), chi_lo


def _chi_grid(chi_rec, chi_lo, n_uniform, n_log, chi_split=None):
    if n_uniform <= n_log + 8:
        raise RuntimeError("проекция C: n_uniform слишком мало")
    n_hi = n_uniform - n_log + 1
    dln = math.log(1000.0) / (n_log - 1.0)
    if chi_split is None:
        chi_split = chi_rec / (dln * (n_hi - 1) + 1.0)
        chi_split = min(chi_split, 0.5 * chi_rec)
        chi_split = max(chi_split, chi_lo * 1.001)
    cu = np.concatenate([
        np.geomspace(chi_split * 1e-3, chi_split, n_log),
        np.linspace(chi_split, chi_rec, n_hi)[1:]])
    return cu


def _source_weights(chi, phi_w, chi_rec, n_uniform, n_log, chi_split):
    sp, chi_lo = _profile_spline(chi, phi_w, chi_rec)
    cu = _chi_grid(chi_rec, chi_lo, n_uniform, n_log, chi_split)
    pw = sp(np.clip(cu, chi_lo, chi_rec))
    src = -2.0 * (chi_rec - cu) / (chi_rec * cu) * pw
    w = np.zeros_like(cu)
    w[1:-1] = 0.5 * (cu[2:] - cu[:-2])
    w[0] = 0.5 * (cu[1] - cu[0])
    w[-1] = 0.5 * (cu[-1] - cu[-2])
    return cu, src * w


def bessel_transform_recurrence(x, f, lmax):
    """out[l] = Σ_x j_l(x) f(x), l=0..lmax; x > 0 (произвольная сетка).

    Восходящая рекуррентность устойчива при x > l.  В окне
    |x-l| <~ 10 l^(1/3) значение берётся из scipy.special.spherical_jn,
    ниже окна — полупорядковая функция Бесселя.  Возвращает массив длины lmax+1.
    """
    x = np.asarray(x, dtype=float)
    f = np.asarray(f, dtype=float)
    if x.shape != f.shape:
        raise RuntimeError("bessel_transform_recurrence: форма x != f")
    if np.any(x <= 0.0):
        raise RuntimeError("bessel_transform_recurrence: x должен быть > 0")
    out = np.zeros(lmax + 1)
    jm = np.sin(x) / x
    jt = np.sin(x) / (x * x) - np.cos(x) / x
    out[0] = jm @ f
    if lmax >= 1:
        out[1] = jt @ f
    for l in range(1, lmax):
        lp = l + 1
        jn = ((2.0 * l + 1.0) / x) * jt - jm
        lim_hi = lp + 10.0 * lp ** (1.0 / 3.0)
        lim_lo = lp - 10.0 * lp ** (1.0 / 3.0)
        m = x < lim_hi
        if np.any(m):
            # Even a tiny nonzero j_l can dominate a small-k transfer.
            below = x < lim_lo
            xb = x[below]
            jn[below] = np.sqrt(np.pi / (2 * xb)) * jv(lp + 0.5, xb)
            win = m & (x >= lim_lo)
            if np.any(win):
                jn[win] = spherical_jn(lp, x[win])
        out[lp] = jn @ f
        jm, jt = jt, jn
    return out


def project_delta_phi(chi, phi_w, ls, k, chi_rec,
                      n_uniform=10000, n_log=400, chi_split=None,
                      method="recurrence"):
    """Δ_φ(k,L) для массива L (k в единицах H0)."""
    cu, f = _source_weights(chi, phi_w, chi_rec, n_uniform, n_log, chi_split)
    x = k * cu
    ls = np.asarray(ls, dtype=int)
    if method == "recurrence":
        all_j = bessel_transform_recurrence(x, f, int(np.max(ls)))
        return all_j[ls]
    if method == "direct":
        out = np.empty(len(ls))
        f_l = ls.astype(float)
        for start in range(0, len(ls), 64):
            part = f_l[start:start + 64]
            J = spherical_jn(part[:, None], x[None, :])
            out[start:start + len(part)] = J @ f
        return out
    raise ValueError(f"неизвестный метод проекции {method!r}")


def limber_delta_phi(chi, phi_w, ls, k, chi_rec):
    """Диагностическая Limber-проекция (высокие L)."""
    sp, chi_lo = _profile_spline(chi, phi_w, chi_rec)
    ls = np.asarray(ls, dtype=float)
    out = np.zeros(len(ls))
    for i, L in enumerate(ls):
        nu = L + 0.5
        xchi = nu / k
        if xchi < chi_lo or xchi > chi_rec:
            continue
        pw = float(sp(min(max(xchi, chi_lo), chi_rec)))
        f = -2.0 * (chi_rec - xchi) / (chi_rec * xchi) * pw
        out[i] = math.sqrt(math.pi / (2.0 * L + 1.0)) * f / k
    return out


def integrate_cl_pp(ks, PH, lmax, excluded=None,
                    tail_ks=None, tail_PH=None):
    """C_L^φφ (dimensionless) для L=2..lmax по k-сетке (как в C).

    ks: (nk,) Мпк^-1 (порядок возрастания); PH: (nk, lmax-1) для L=2..lmax.
    excluded: индексы строк, исключаемые из интеграла (например [87,88,89]).
    tail_ks/tail_PH: необязательный хвост k>0.3, подмешиваемый в интеграл.
    """
    ks = np.asarray(ks, dtype=float)
    PH = np.asarray(PH, dtype=float)
    if (ks.ndim != 1 or ks.size < 2 or not np.isfinite(ks).all()
            or (ks <= 0).any() or (np.diff(ks) <= 0).any() or lmax < 2):
        raise ValueError("positive strictly increasing k grid required")
    if (tail_ks is None) != (tail_PH is None):
        raise ValueError("tail grid and transfers must be supplied together")
    if PH.shape != (len(ks), lmax - 1):
        raise RuntimeError(f"integrate_cl_pp: PH {PH.shape} != "
                           f"({len(ks)}, {lmax - 1})")
    keep = np.ones(len(ks), dtype=bool)
    if excluded is not None and np.size(excluded):
        idx = np.asarray(excluded)
        if (idx.ndim != 1 or idx.dtype.kind not in "iu" or np.any(idx < 0)
                or np.any(idx >= len(ks)) or len(np.unique(idx)) != idx.size):
            raise ValueError("invalid exclusion list")
        keep[idx] = False
    if not (keep[1:] & keep[:-1]).any() or not np.isfinite(PH[keep]).all():
        raise ValueError("no valid interval or nonfinite transfers")
    if tail_ks is not None and tail_PH is not None:
        tks = np.asarray(tail_ks, dtype=float)
        tPH = np.asarray(tail_PH, dtype=float)
        if (tks.ndim != 1 or not tks.size or not np.isfinite(tks).all()
                or (np.diff(tks) <= 0).any() or not np.isfinite(tPH).all()):
            raise ValueError("invalid tail")
        if tPH.shape != (len(tks), lmax - 1):
            raise RuntimeError("integrate_cl_pp: форма tail_PH не совпадает")
        if tks[0] <= ks[-1]:
            raise RuntimeError("integrate_cl_pp: хвост начинается не после "
                               "основной сетки")
        ks_pp = np.concatenate([ks, tks])
        PH_pp = np.vstack([PH, tPH])
        keep_pp = np.concatenate([keep, np.ones(len(tks), dtype=bool)])
    else:
        ks_pp = ks
        PH_pp = PH
        keep_pp = keep
    kept = np.flatnonzero(keep_pp)
    runs = np.split(kept, np.flatnonzero(np.diff(kept) > 1) + 1)
    base = (ks_pp / K0)[:, None] ** (NS - 1.0)
    pref = (16.0 * math.pi / 9.0) * A_S
    total = np.zeros(lmax - 1)
    for r in runs:
        if len(r) < 2:
            continue
        total += np.trapezoid((PH_pp[r] ** 2) * base[r],
                              x=np.log(ks_pp[r]), axis=0)
    return pref * total
