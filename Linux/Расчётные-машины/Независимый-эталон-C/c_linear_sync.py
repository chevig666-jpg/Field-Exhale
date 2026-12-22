"""C: независимый линейный расчёт CMB в ньютоновской калибровке.

Модуль C (независимый эталон/валидатор).  Не импортирует cmb11b.py,
cmb11b_cl.py, solver.py, perturb.py, growth.py и не читает наши PH/TH/EH
как источник физики.  Физика: каноническое поле V(phi)=1/2 m^2 phi^2,
конформная связь только с CDM (beta=dc), фотоны с поляризацией,
безмассовые нейтрино, барионы без cs2b (как в семейном конвейере:
только гравитация и томсоновский drag).

Амендация 20.12.2026: калибровка C — ньютоновская (см.
Отчёты-расчётов/амендация_C_калибровка_20261220.md); синхронные
соотношения проверяются отдельно как диагностика.

Состояние (полная стадия), раскладка:
    [Dg, qg, Pg, J(l=3..lmax), Dc, vc, Db, vb, Dr, qr, Pr,
     G(l=3..lmax), E(l=2..lmax), chi, chip, Phi]
Интегрирование по N = ln a; производные в RHS — d/dN.
"""
from __future__ import annotations

import math
import os
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, make_interp_spline

SQ6 = math.sqrt(6.0)

A_START = 1e-6
A_TC = 1.0 / 20001.0
LMAX = 200

# Численный режим C фиксируется здесь до первых чисел C:
C_METHOD_TC = "LSODA"
C_METHOD_FULL = "LSODA"
C_RTOL = 1e-10
C_ATOL = 1e-14
C_FULL_RTOL = 1e-10
C_FULL_ATOL = 1e-14


class _SplitSpline:
    """Пятая степень в глубине таблицы, кубическая на последнем шаге."""

    def __init__(self, hi, lo, xsplit):
        self.hi = hi
        self.lo = lo
        self.xsplit = float(xsplit)

    def __call__(self, x):
        arr = np.asarray(x)
        if arr.ndim == 0:
            val = float(arr)
            spl = self.lo if val > self.xsplit else self.hi
            return float(spl(val))
        return np.where(arr > self.xsplit, self.lo(arr), self.hi(arr))

    def derivative(self):
        return _SplitSpline(self.hi.derivative(), self.lo.derivative(),
                            self.xsplit)


def _split_spline(N, values):
    hi = make_interp_spline(N, values, k=5)
    lo = CubicSpline(N, values)
    return _SplitSpline(hi, lo, N[-2])


class CBg:
    """Фон C: только таблицы замороженного npz; без клампа w."""

    def __init__(self, path):
        self.path = os.path.abspath(path) if isinstance(path, (str, os.PathLike)) else "<verified early table>"
        with np.load(path, allow_pickle=False) as archive:
            d = {key: archive[key] for key in archive.files}
        self.d = d
        a = np.asarray(d["a"], dtype=float)
        if (a.ndim != 1 or len(a) < 6 or a[0] <= 0 or a[-1] != 1
                or np.any(np.diff(a) <= 0)):
            raise ValueError("background must cover (a_min ... 1] in increasing order")
        for key, values in d.items():
            if not np.isfinite(values).all() or values.shape not in ((), a.shape):
                raise ValueError(f"invalid background field {key}")
        for key in ("H_conf", "rho_c", "eta", "opacity"):
            if np.any(d[key] <= 0):
                raise ValueError(f"nonpositive background field {key}")
        if np.any(np.diff(d["eta"]) <= 0) or np.max(d["g"]) <= 0:
            raise ValueError("invalid distance or visibility")
        N = np.log(a)
        self.N = N
        self.a = a
        self.Hc = _split_spline(N, np.asarray(d["H_conf"], float))
        self.eta = CubicSpline(N, np.asarray(d["eta"], float))
        self.tau = CubicSpline(N, np.asarray(d["tau"], float))
        self.g = CubicSpline(N, np.asarray(d["g"], float))
        self.op = CubicSpline(N, np.asarray(d["opacity"], float))
        self.rc = _split_spline(N, np.asarray(d["rho_c"], float))
        self.rb = CubicSpline(N, np.asarray(d["rho_b"], float))
        self.rg = CubicSpline(N, np.asarray(d["rho_g"], float))
        self.rn = CubicSpline(N, np.asarray(d["rho_nu"], float))
        self.u = _split_spline(N, np.asarray(d["u"], float))
        self.x = _split_spline(N, np.asarray(d["x"], float))
        self.V = CubicSpline(N, np.asarray(d["V"], float))
        self.dV = CubicSpline(N, np.asarray(d["dV"], float))
        self._dlnE_table = CubicSpline(N, np.asarray(d["dlnE"], float))
        _Hc_d = self.Hc.derivative()
        self._Hc_d = _Hc_d

        self.Ob = float(d["Ob"])
        self.Og = float(d["Og"])
        self.Onu = float(d["Onu"])
        self.Oc = float(d["Oc"])
        self.Om = float(d["Om"])
        self.h = float(d["h"])
        self.neff = float(d["neff"])
        self.dc = float(d["dc"])
        self.m_bg = float(d["m_bg"])
        self.m_pert = float(d["m_pert"])
        self.eps = float(d["eps"])
        self.zstar = float(d["zstar"])
        self.rstar = float(d["rstar"])
        self.rdrag = float(d["rdrag"])
        self.eta0 = float(self.eta(0.0))
        self.tau_today = float(self.tau(0.0))
        self.rec_index = int(np.argmax(d["g"]))
        self.chi_rec = self.eta0 - float(d["eta"][self.rec_index])

    def check_start(self, a_start):
        if not self.a[0] <= a_start < 1:
            raise ValueError(f"start {a_start} outside [{self.a[0]}, 1)")

    def dlnE(self, N):
        # dlnE = Hc'/Hc - 1 — из того же сплайна Hc, что и в семейном
        # фоне (согласованные производные).
        return float(self._Hc_d(N)) / float(self.Hc(N)) - 1.0

    def H0_mpc(self):
        return 100.0 * self.h / 299792.458

    def chi_of_N(self, N):
        return self.eta0 - float(self.eta(N))

    def chi_star(self):
        """χ* = η0 − η(z*) в единицах H0^-1 (по сплайну eta)."""
        Nstar = -math.log1p(self.zstar)
        return self.eta0 - float(self.eta(Nstar))

    def background_checks(self, ref=None):
        """Проверки §2.3 пререгистрации C.  Возвращает dict с числами."""
        a = self.a
        N = self.N
        Hc = np.asarray(self.Hc(N), float)
        rc = np.asarray(self.rc(N), float)
        rb = 3.0 * self.Ob * a**-3
        rg = 3.0 * self.Og * a**-4
        rn = 3.0 * self.Onu * a**-4
        E = Hc / a
        y2 = self.m_bg**2 * np.asarray(self.u(N), float)**2 / (6.0 * E**2)
        x = np.asarray(self.x(N), float)
        rho_phi_field = 3.0 * E**2 * (x**2 + y2)
        total = 3.0 * E**2
        rho_phi_rec = total - (rc + rb + rg + rn)
        # Баланс H_conf по табличным/полевым величинам:
        # |3E^2 - (rc+rb+rg+rn+rho_phi_field)| / (3E^2).
        Hbal = np.max(np.abs(total - (rc + rb + rg + rn + rho_phi_field))
                      / total)
        # Реконструкция rho_phi из H_conf — только диагностика; в раннюю
        # эпоху rho_phi << rho_rad, поэтому сравниваем невязку с полной
        # плотностью, а не с самой rho_phi (иначе 1e-16-сокращение даёт
        # бессмысленные 1e300).
        rec_err_total = np.max(np.abs(rho_phi_rec - rho_phi_field) / total)
        # Табличная согласованность x,u,V,dV:
        u = np.asarray(self.u(N), float)
        V = np.asarray(self.V(N), float)
        dV = np.asarray(self.dV(N), float)
        V_rel = np.max(np.abs(V - 0.5 * self.m_bg**2 * u**2)
                       / np.maximum(np.abs(V), 1e-300))
        dV_rel = np.max(np.abs(dV - self.m_bg**2 * u)
                        / np.maximum(np.abs(dV), 1e-300))
        out = dict(
            H_conf_balance_rel=float(Hbal),
            rho_phi_reconstruction_rel=float(rec_err_total),
            rho_phi_rec_min=float(np.min(rho_phi_rec)),
            rho_phi_rec_max=float(np.max(rho_phi_rec)),
            V_identity_rel=float(V_rel),
            dV_identity_rel=float(dV_rel),
            finite=bool(np.all(np.isfinite(Hc))
                        and np.all(np.isfinite(rc))
                        and np.all(np.isfinite(x))
                        and np.all(np.isfinite(u))
                        and np.all(np.isfinite(V))
                        and np.all(np.isfinite(dV))
                        and np.all(np.isfinite(rb))
                        and np.all(np.isfinite(rg))
                        and np.all(np.isfinite(rn))),
        )
        if self.dc == 0.0:
            ratio = rc / (3.0 * self.Oc * a**-3)
            out["rho_c_ratio_min"] = float(np.min(ratio))
            out["rho_c_ratio_max"] = float(np.max(ratio))
            out["rho_c_ratio_err"] = float(np.max(np.abs(ratio - 1.0)))
        else:
            out["rho_c_ratio_err"] = None
        # Внутренняя согласованность eta: d eta/dN = 1/Hc.
        from scipy.integrate import cumulative_trapezoid
        eta = np.asarray(self.eta(N), float)
        integ = cumulative_trapezoid(1.0 / Hc, N, initial=0.0)
        eta_diff = (self.eta0 - eta) - (integ[-1] - integ)
        out["eta_integral_rel_err"] = float(np.max(np.abs(eta_diff))
                                            / self.eta0)
        out["chi_star_mpc"] = float(self.chi_star() / self.H0_mpc())
        if self.dc == 0 and ref is not None:
            zref = float(ref["zstar"])
            rref = float(ref["rstar"])
            rdref = float(ref["rdrag"])
            chiref_mpc = float(ref["chi_star_Mpc"])
            chi_mpc = out["chi_star_mpc"]
            out["zstar_rel_err"] = abs(self.zstar - zref) / abs(zref)
            out["rstar_rel_err"] = abs(self.rstar - rref) / abs(rref)
            out["rdrag_rel_err"] = abs(self.rdrag - rdref) / abs(rdref)
            out["chi_star_rel_err"] = abs(chi_mpc - chiref_mpc) / abs(chiref_mpc)
            out["chi_star_ref_mpc"] = chiref_mpc
        else:
            if ref is None or self.dc != 0.06:
                raise ValueError("explicit recombination reference required")
            # Frozen table metadata. This verifies consistency, not a second solver.
            for key in ("zstar", "rstar", "rdrag"):
                target = float(ref[key])
                if not np.isfinite(target) or target <= 0:
                    raise ValueError(f"invalid reference {key}")
                out[key + "_table_diff"] = getattr(self, key) - target
                out[key + "_rel_err"] = abs(out[key + "_table_diff"]) / target
            nstar = -math.log1p(self.zstar)
            distance = integ[-1] - np.interp(nstar, N, integ)
            out["chi_star_rel_err"] = abs(self.chi_star() / distance - 1)
        return out


# ---------------------------------------------------------------------------
# Раскладка состояния
# ---------------------------------------------------------------------------
class Layout:
    def __init__(self, lmax):
        if lmax < 4:
            raise ValueError("lmax < 4")
        self.lmax = int(lmax)
        self.nJ = lmax - 2
        self.nG = lmax - 2
        self.nE = lmax - 1
        i = 0
        self.Dg = i; i += 1
        self.qg = i; i += 1
        self.Pg = i; i += 1
        self.J = i; i += self.nJ
        self.Dc = i; i += 1
        self.vc = i; i += 1
        self.Db = i; i += 1
        self.vb = i; i += 1
        self.Dr = i; i += 1
        self.qr = i; i += 1
        self.Pr = i; i += 1
        self.G = i; i += self.nG
        self.E = i; i += self.nE
        self.chi = i; i += 1
        self.chip = i; i += 1
        self.Phi = i; i += 1
        self.size = i

    def unpack(self, y):
        return dict(
            Dg=y[self.Dg], qg=y[self.qg], Pg=y[self.Pg],
            J=y[self.J:self.J + self.nJ],
            Dc=y[self.Dc], vc=y[self.vc], Db=y[self.Db], vb=y[self.vb],
            Dr=y[self.Dr], qr=y[self.qr], Pr=y[self.Pr],
            G=y[self.G:self.G + self.nG],
            E=y[self.E:self.E + self.nE],
            chi=y[self.chi], chip=y[self.chip], Phi=y[self.Phi],
        )


class LayoutTC:
    """Сжатая раскладка стадии тесной связи (без J/Pg/E)."""

    def __init__(self, lmax):
        self.lmax = int(lmax)
        self.nG = lmax - 2
        i = 0
        self.Dg = i; i += 1
        self.qg = i; i += 1
        self.Dc = i; i += 1
        self.vc = i; i += 1
        self.Dr = i; i += 1
        self.qr = i; i += 1
        self.Pr = i; i += 1
        self.G = i; i += self.nG
        self.chi = i; i += 1
        self.chip = i; i += 1
        self.Phi = i; i += 1
        self.size = i

    def unpack(self, y):
        return dict(
            Dg=y[self.Dg], qg=y[self.qg], Dc=y[self.Dc], vc=y[self.vc],
            Dr=y[self.Dr], qr=y[self.qr], Pr=y[self.Pr],
            G=y[self.G:self.G + self.nG],
            chi=y[self.chi], chip=y[self.chip], Phi=y[self.Phi],
        )


# ---------------------------------------------------------------------------
# Физика: метрика, поле, RHS
# ---------------------------------------------------------------------------
def _background_at(N, b):
    a = math.exp(N)
    Hc = float(b.Hc(N))
    op = float(b.op(N))
    E = Hc / a
    rc = float(b.rc(N))
    rb = 3.0 * b.Ob * a**-3
    rg = 3.0 * b.Og * a**-4
    rn = 3.0 * b.Onu * a**-4
    u = float(b.u(N))
    x = float(b.x(N))
    dlnE = b.dlnE(N)
    Oc = rc / (3.0 * E * E)
    return a, Hc, op, E, rc, rb, rg, rn, u, x, dlnE, Oc


def _metric(Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, chi, chip, Phi,
            k, a, Hc, rc, rb, rg, rn, u, x, E, m_bg):
    delta_f = rg * Dg + rn * Dr + rb * Db + rc * Dc
    q_f = rg * qg + rn * qr + rb * vb + rc * vc
    Pi = rg * Pg + rn * Pr
    drho0 = SQ6 * E * E * x * chip + m_bg * m_bg * u * chi
    q_phi = k * E * SQ6 * x * chi / a
    Psi = Phi - a * a * Pi / (k * k)
    Phi_p = a * a * (q_f + q_phi) / (2.0 * k) - Hc * Psi
    delta = delta_f + drho0 - 6.0 * E * E * x * x * Psi
    q = q_f + q_phi
    return Phi, Psi, Phi_p, delta, q, Pi


def _field_rhs(chi, chip, Dc, k, a, Hc, E, dlnE, u, x,
               m_bg, m_pert, dc, Oc, Psi, Phi_p, Psi_p):
    S = (SQ6 * x * (Psi_p + 3.0 * Phi_p) / Hc
         - 2.0 * m_bg * m_bg * u * Psi / (E * E)
         - 3.0 * dc * Oc * Dc
         - 6.0 * dc * Oc * Psi)
    dchi = chip
    dchip = (-(3.0 + dlnE) * chip
             - ((k * k + a * a * m_pert * m_pert) / (Hc * Hc)) * chi
             + S)
    return dchi, dchip


def _polter(Pg, E0):
    return 0.1 * Pg + 0.6 * E0


def rhs_full(N, y, k, b, lay):
    a, Hc, op, E, rc, rb, rg, rn, u, x, dlnE, Oc = _background_at(N, b)
    s = lay.unpack(y)
    Dg, qg, Pg = s["Dg"], s["qg"], s["Pg"]
    J = s["J"]
    Dc, vc, Db, vb = s["Dc"], s["vc"], s["Db"], s["vb"]
    Dr, qr, Pr = s["Dr"], s["qr"], s["Pr"]
    G, Epol = s["G"], s["E"]
    chi, chip, Phi = s["chi"], s["chip"], s["Phi"]
    lmax = lay.lmax

    polter = _polter(Pg, Epol[0])
    dPg = -k * (3.0 * J[0] - 2.0 * qg) / 5.0 - op * Pg + op * polter
    dPr = -k * (3.0 * G[0] - 2.0 * qr) / 5.0
    Pi = rg * Pg + rn * Pr
    Pi_p = -4.0 * Hc * Pi + rg * dPg + rn * dPr
    Phi, Psi, Phi_p, delta, q, Pi = _metric(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, chi, chip, Phi,
        k, a, Hc, rc, rb, rg, rn, u, x, E, b.m_bg)
    Psi_p = Phi_p - (2.0 * a * a * Hc * Pi + a * a * Pi_p) / (k * k)
    dchi, dchip = _field_rhs(
        chi, chip, Dc, k, a, Hc, E, dlnE, u, x, b.m_bg, b.m_pert,
        b.dc, Oc, Psi, Phi_p, Psi_p)

    dDg = -k * qg + 4.0 * Phi_p
    dqg = (-2.0 * k * Pg / 3.0 + k * Dg / 3.0 + 4.0 * k * Psi / 3.0
           + op * (4.0 * vb / 3.0 - qg))
    lJ = 3 + np.arange(lay.nJ)
    Jm = np.concatenate([[Pg], J[:-1]])
    Jp = np.concatenate([J[1:], [0.0]])
    dJ = -k / (2.0 * lJ + 1.0) * ((lJ + 1.0) * Jp - lJ * Jm) - op * J
    dDc = -k * vc + 3.0 * Phi_p + b.dc * Hc * chip
    dvc = (k * Psi - Hc * vc + b.dc * k * chi
           - b.dc * Hc * SQ6 * x * vc)
    dDb = -k * vb + 3.0 * Phi_p
    dvb = k * Psi + op * (qg - 4.0 * vb / 3.0) * rg / rb - Hc * vb
    dDr = -k * qr + 4.0 * Phi_p
    dqr = -2.0 * k * Pr / 3.0 + k * Dr / 3.0 + 4.0 * k * Psi / 3.0
    lG = 3 + np.arange(lay.nG)
    Gm = np.concatenate([[Pr], G[:-1]])
    Gp = np.concatenate([G[1:], [0.0]])
    dG = -k / (2.0 * lG + 1.0) * ((lG + 1.0) * Gp - lG * Gm)
    lE = 2 + np.arange(lay.nE)
    Em = np.concatenate([[0.0], Epol[:-1]])
    Ep = np.concatenate([Epol[1:], [0.0]])
    src = np.zeros(lay.nE)
    src[0] = op * polter
    dE = (-k / (2.0 * lE + 1.0)
          * ((lE + 3.0) * (lE - 1.0) / (lE + 1.0) * Ep - lE * Em)
          - op * Epol + src)
    dE[0] = -(k / 3.0) * Epol[1] - op * Epol[0] + op * polter
    out = np.empty(lay.size)
    out[lay.Dg] = dDg
    out[lay.qg] = dqg
    out[lay.Pg] = dPg
    out[lay.J:lay.J + lay.nJ] = dJ
    out[lay.Dc] = dDc
    out[lay.vc] = dvc
    out[lay.Db] = dDb
    out[lay.vb] = dvb
    out[lay.Dr] = dDr
    out[lay.qr] = dqr
    out[lay.Pr] = dPr
    out[lay.G:lay.G + lay.nG] = dG
    out[lay.E:lay.E + lay.nE] = dE
    out[lay.chi] = Hc * dchi
    out[lay.chip] = Hc * dchip
    out[lay.Phi] = Phi_p
    return out / Hc


def rhs_tc(N, y, k, b, lay):
    a, Hc, op, E, rc, rb, rg, rn, u, x, dlnE, Oc = _background_at(N, b)
    s = lay.unpack(y)
    Dg, qg = s["Dg"], s["qg"]
    Dc, vc = s["Dc"], s["vc"]
    Db, vb = 0.75 * Dg, 0.75 * qg
    Dr, qr, Pr = s["Dr"], s["qr"], s["Pr"]
    G = s["G"]
    chi, chip, Phi = s["chi"], s["chip"], s["Phi"]
    Pg = 0.0
    dPr = -k * (3.0 * G[0] - 2.0 * qr) / 5.0
    Pi = rn * Pr
    Pi_p = -4.0 * Hc * Pi + rn * dPr
    Phi, Psi, Phi_p, delta, q, Pi = _metric(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, chi, chip, Phi,
        k, a, Hc, rc, rb, rg, rn, u, x, E, b.m_bg)
    Psi_p = Phi_p - (2.0 * a * a * Hc * Pi + a * a * Pi_p) / (k * k)
    dchi, dchip = _field_rhs(
        chi, chip, Dc, k, a, Hc, E, dlnE, u, x, b.m_bg, b.m_pert,
        b.dc, Oc, Psi, Phi_p, Psi_p)
    R = 3.0 * rb / (4.0 * rg)
    dDg = -k * qg + 4.0 * Phi_p
    dqg = (k * Dg / (3.0 * (1.0 + R)) + 4.0 * k * Psi / 3.0
           - R / (1.0 + R) * Hc * qg)
    dDc = -k * vc + 3.0 * Phi_p + b.dc * Hc * chip
    dvc = (k * Psi - Hc * vc + b.dc * k * chi
           - b.dc * Hc * SQ6 * x * vc)
    dDr = -k * qr + 4.0 * Phi_p
    dqr = -2.0 * k * Pr / 3.0 + k * Dr / 3.0 + 4.0 * k * Psi / 3.0
    lG = 3 + np.arange(lay.nG)
    Gm = np.concatenate([[Pr], G[:-1]])
    Gp = np.concatenate([G[1:], [0.0]])
    dG = -k / (2.0 * lG + 1.0) * ((lG + 1.0) * Gp - lG * Gm)
    out = np.empty(lay.size)
    out[lay.Dg] = dDg
    out[lay.qg] = dqg
    out[lay.Dc] = dDc
    out[lay.vc] = dvc
    out[lay.Dr] = dDr
    out[lay.qr] = dqr
    out[lay.Pr] = dPr
    out[lay.G:lay.G + lay.nG] = dG
    out[lay.chi] = Hc * dchi
    out[lay.chip] = Hc * dchip
    out[lay.Phi] = Phi_p
    return out / Hc


# ---------------------------------------------------------------------------
# Начальные условия (адиабатическая мода, Phi0=1)
# ---------------------------------------------------------------------------
def _phi_constraint_ld(y_tc, k, b, N, lay_tc):
    """Phi из пуассоновского ограничения в longdouble (начальное)."""
    a = float(np.exp(N)); Hc = float(b.Hc(N)); E = Hc / a
    rc = float(b.rc(N)); rb = 3.0 * b.Ob * a**-3
    rg = 3.0 * b.Og * a**-4; rn = 3.0 * b.Onu * a**-4
    u = float(b.u(N)); x = float(b.x(N))
    s = lay_tc.unpack(y_tc)
    Dg, qg, Dc, vc = s["Dg"], s["qg"], s["Dc"], s["vc"]
    Db, vb = 0.75 * Dg, 0.75 * qg
    Dr, qr, Pr = s["Dr"], s["qr"], s["Pr"]
    chi, chip = s["chi"], s["chip"]
    ld = np.longdouble
    a_ld = ld(a); Hc_ld = ld(Hc); E_ld = Hc_ld / a_ld
    rc_ld = ld(rc); rb_ld = 3 * ld(b.Ob) * a_ld**-3
    rg_ld = 3 * ld(b.Og) * a_ld**-4; rn_ld = 3 * ld(b.Onu) * a_ld**-4
    u_ld = ld(u); x_ld = ld(x)
    Dg_ld, qg_ld, Dc_ld, vc_ld = map(ld, (Dg, qg, Dc, vc))
    Db_ld, vb_ld, Dr_ld, qr_ld, Pr_ld = map(ld, (Db, vb, Dr, qr, Pr))
    chi_ld, chip_ld = ld(chi), ld(chip)
    delta_f = (rg_ld * Dg_ld + rn_ld * Dr_ld + rb_ld * Db_ld
               + rc_ld * Dc_ld)
    q_f = (rg_ld * qg_ld + rn_ld * qr_ld + rb_ld * vb_ld
           + rc_ld * vc_ld)
    Pi = rn_ld * Pr_ld
    drho0 = ld(SQ6) * E_ld * E_ld * x_ld * chip_ld + ld(b.m_bg)**2 * u_ld * chi_ld
    q_phi = ld(k) * E_ld * ld(SQ6) * x_ld * chi_ld / a_ld
    k_ld = ld(k)
    A = (delta_f + drho0 + 3 * Hc_ld * (q_f + q_phi) / k_ld
         + 6 * E_ld * E_ld * x_ld * x_ld * a_ld * a_ld * Pi / (k_ld * k_ld))
    D = 2 * (k_ld * k_ld - 3 * a_ld * a_ld * E_ld * E_ld * x_ld * x_ld)
    return float(-a_ld * a_ld * A / D)


def initial_tc(k, b, a_start, lay_tc):
    b.check_start(a_start)
    a = a_start
    N0 = math.log(a)
    Hc = float(b.Hc(N0))
    rc = float(b.rc(N0))
    rb = 3.0 * b.Ob * a**-3
    rg = 3.0 * b.Og * a**-4
    rn = 3.0 * b.Onu * a**-4
    E = Hc / a
    x = float(b.x(N0))
    Phi0 = 1.0
    Sig = (4.0 / 3.0) * (rg + rn) + rb + rc
    ld = np.longdouble
    a_ld = ld(a); Hc_ld = ld(Hc); E_ld = ld(E); x_ld = ld(x)
    rc_ld = ld(rc); rb_ld = ld(rb); rg_ld = ld(rg); rn_ld = ld(rn)
    Sig_ld = (ld(4) / 3) * (rg_ld + rn_ld) + rb_ld + rc_ld
    k_ld = ld(k); Phi0_ld = ld(Phi0)
    v0_ld = (2 * k_ld * Phi0_ld * (rg_ld + rn_ld
                                   + ld(0.75) * (rb_ld + rc_ld)
                                   - k_ld * k_ld / (a_ld * a_ld)
                                   + 3 * E_ld * E_ld * x_ld * x_ld)
             / (3 * Hc_ld * Sig_ld))
    v0 = float(v0_ld)
    y = np.zeros(lay_tc.size)
    y[lay_tc.Dg] = -2.0 * Phi0
    y[lay_tc.qg] = (4.0 / 3.0) * v0
    y[lay_tc.Dc] = -1.5 * Phi0
    y[lay_tc.vc] = v0
    y[lay_tc.Dr] = -2.0 * Phi0
    y[lay_tc.qr] = (4.0 / 3.0) * v0
    y[lay_tc.Pr] = 0.0
    # G=0, chi=chip=0
    y[lay_tc.Phi] = _phi_constraint_ld(y, k, b, N0, lay_tc)
    return y


def state_full_from_tc(y_tc, lay_tc, lay):
    s = lay_tc.unpack(y_tc)
    Dg, qg = s["Dg"], s["qg"]
    y = np.zeros(lay.size)
    y[lay.Dg] = Dg
    y[lay.qg] = qg
    y[lay.Pg] = 0.0
    y[lay.Dc] = s["Dc"]
    y[lay.vc] = s["vc"]
    y[lay.Db] = 0.75 * Dg
    y[lay.vb] = 0.75 * qg
    y[lay.Dr] = s["Dr"]
    y[lay.qr] = s["qr"]
    y[lay.Pr] = s["Pr"]
    y[lay.G:lay.G + lay.nG] = s["G"]
    y[lay.chi] = s["chi"]
    y[lay.chip] = s["chip"]
    y[lay.Phi] = s["Phi"]
    return y


def make_grid(nrec=2200, a_start=A_START):
    z1 = np.geomspace(1.0 / a_start - 1.0, 1700.0, 100)
    z2 = np.linspace(1700.0, 600.0, nrec)
    z3 = np.geomspace(600.0, 1e-3, 200)
    z = np.unique(np.concatenate([z1, z2, z3]))
    N = np.sort(-np.log1p(z))
    N[0] = np.log(a_start)
    return N


def solve_k(k, b, N=None, lmax=LMAX, a_start=A_START, a_tc=A_TC,
            method_tc=C_METHOD_TC, method_full=C_METHOD_FULL,
            rtol=C_RTOL, atol=C_ATOL, full_rtol=C_FULL_RTOL,
            full_atol=C_FULL_ATOL, stats=None, verbose=False):
    """Решение для одного k (в единицах H0).  Возвращает (N, Y, stats)."""
    import time
    t0 = time.time()
    b.check_start(a_start)
    if not (a_start < a_tc < 1 and np.isfinite(k) and k > 0):
        raise ValueError("invalid k or switch time")
    if N is None:
        N = np.unique(np.r_[make_grid(a_start=a_start), b.N[b.rec_index], 0.0])
    N = np.asarray(N, dtype=float)
    if (N.ndim != 1 or not N.size or not np.isfinite(N).all()
            or N.min() < math.log(a_start) - 2e-14 or N.max() > 0):
        raise ValueError("source grid outside solution")
    lay = Layout(lmax)
    lay_tc = LayoutTC(lmax)
    N0 = math.log(a_start)
    Ntc = math.log(a_tc)
    y0 = initial_tc(k, b, a_start, lay_tc)
    eval_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    s1 = solve_ivp(rhs_tc, (N0, Ntc), y0, method=method_tc,
                   rtol=rtol, atol=atol, t_eval=eval_tc,
                   args=(k, b, lay_tc))
    if not s1.success:
        raise RuntimeError("tc: " + s1.message)
    y1 = state_full_from_tc(s1.y[:, -1], lay_tc, lay)
    eval_full = np.unique(np.concatenate(
        ([Ntc], N[(N > Ntc) & (N < 0.0)], [0.0])))
    kw = {}
    if method_full in ("Radau", "BDF"):
        kw["jac"] = make_sparse_jac(k, b, lay)
    elif method_full == "LSODA":
        jac_sp = make_sparse_jac(k, b, lay)
        def jac_dense(t, y, *args):
            return jac_sp(t, y, *args).toarray()
        kw["jac"] = jac_dense
    s2 = solve_ivp(rhs_full, (Ntc, 0.0), y1, method=method_full,
                   rtol=full_rtol, atol=full_atol, t_eval=eval_full,
                   args=(k, b, lay), **kw)
    if not s2.success:
        raise RuntimeError("full: " + s2.message)
    Nsol = np.concatenate([s1.t, s2.t[1:]])
    Ytc = np.column_stack([
        state_full_from_tc(s1.y[:, i], lay_tc, lay)
        for i in range(s1.y.shape[1])
    ])
    Ysol = np.concatenate([Ytc, s2.y[:, 1:]], axis=1)
    idx = np.searchsorted(Nsol, N)
    if np.any(idx >= len(Nsol)) or not np.allclose(
            Nsol[idx], N, rtol=0.0, atol=2e-13):
        raise RuntimeError("ODE output grid does not match source grid")
    Y = Ysol[:, idx]
    if not np.all(np.isfinite(Y)):
        raise RuntimeError("нефинитные значения в решении")
    if stats is not None:
        stats["nfev_tc"] = int(s1.nfev)
        stats["nfev_full"] = int(s2.nfev)
        stats["njev_full"] = int(s2.njev)
        stats["nlu_full"] = int(s2.nlu)
        stats["elapsed"] = time.time() - t0
    if verbose:
        print(f"  k={k:.6g} H0: tc {s1.nfev} f, full {s2.nfev} f, "
              f"{time.time() - t0:.2f} s", flush=True)
    return N, Y, stats


def source_profile(k, Y, b, N, lay):
    """Профиль Φ_W(χ) и Φ+Ψ для проекции C_L^φφ."""
    a = np.exp(N)
    Hc = np.asarray(b.Hc(N), float)
    eta = np.asarray(b.eta(N), float)
    rc = np.asarray(b.rc(N), float)
    rb = 3.0 * b.Ob * a**-3
    rg = 3.0 * b.Og * a**-4
    rn = 3.0 * b.Onu * a**-4
    s = lay.unpack(Y)
    Pg = s["Pg"]; Pr = s["Pr"]
    Pi = rg * Pg + rn * Pr
    Phi = s["Phi"]
    Psi = Phi - a * a * Pi / (k * k)
    phi_w = 0.5 * (Phi + Psi)
    chi = b.eta0 - eta
    g = np.asarray(b.g(N), float)
    chi_rec = b.chi_rec
    return dict(chi=chi, phi_w=phi_w, Phi=Phi, Psi=Psi, chi_rec=chi_rec,
                eta=eta, g=g, a=a, Hc=Hc)


# ---------------------------------------------------------------------------
# Разреженный якобиан для Radau (собственная реализация C)
# ---------------------------------------------------------------------------
def jac_pattern_c(lmax):
    """Структурный шаблон якобиана rhs_full (CSC).

    Раскладка Layout: [Dg,qg,Pg, J(3..lmax), Dc,vc,Db,vb, Dr,qr,Pr,
    G(3..lmax), E(2..lmax), chi,chip,Phi].  Шаблон — надмножество
    истинного якобиана при любом фоне (связи dc включены всегда).
    """
    nJ = lmax - 2
    d0 = 3 + nJ
    g0 = d0 + 7
    e0 = g0 + nJ
    nE = lmax - 1
    t0 = e0 + nE
    n = t0 + 3
    J0, G0, E0 = 3, g0, e0
    Dg, qg, Pg = 0, 1, 2
    Dc, vc, Db, vb = d0, d0 + 1, d0 + 2, d0 + 3
    Dr, qr, Pr = d0 + 4, d0 + 5, d0 + 6
    chi, chip, Phi = t0, t0 + 1, t0 + 2
    rows, cols = [], []

    def add(row, deps):
        for col in deps:
            rows.append(row)
            cols.append(col)

    dep_phip = [qg, qr, vb, vc, chi, Phi, Pg, Pr]
    dep_psip = dep_phip + [J0, E0, G0]
    dep_dchip = dep_psip + [chip, chi, Dc]

    add(Dg, dep_phip)
    add(qg, [Dg, qg, Pg, Pr, Phi, vb])
    add(Pg, [J0, qg, Pg, E0])
    for kk in range(nJ):
        row = J0 + kk
        add(row, [row])
        add(row, [Pg] if kk == 0 else [J0 + kk - 1])
        if kk < nJ - 1:
            add(row, [J0 + kk + 1])
    add(Dc, dep_phip + [vc, chip])
    add(vc, [Phi, Pg, Pr, vc, chi])
    add(Db, dep_phip + [vb])
    add(vb, [Phi, Pg, Pr, qg, vb])
    add(Dr, dep_phip + [qr])
    add(qr, [Pr, Dr, Phi, Pg])
    add(Pr, [G0, qr])
    for kk in range(nJ):
        row = G0 + kk
        add(row, [row])
        add(row, [Pr] if kk == 0 else [G0 + kk - 1])
        if kk < nJ - 1:
            add(row, [G0 + kk + 1])
    add(E0, [Pg, E0, E0 + 1])
    for kk in range(1, nE):
        row = E0 + kk
        add(row, [E0 + kk - 1, row])
        if kk < nE - 1:
            add(row, [E0 + kk + 1])
    add(chi, [chip])
    add(chip, dep_dchip)
    add(Phi, dep_phip)

    pairs = sorted(set(zip(rows, cols)))
    rr = np.array([p[0] for p in pairs], dtype=np.int64)
    cc = np.array([p[1] for p in pairs], dtype=np.int64)
    from scipy.sparse import csc_matrix
    return csc_matrix((np.ones(len(rr)), (rr, cc)), shape=(n, n))


def _color_columns(pattern):
    """Жадная раскраска столбцов: один RHS-вызов на цвет."""
    csc = pattern.tocsc()
    n = csc.shape[0]
    rows_of = [csc.indices[csc.indptr[j]:csc.indptr[j + 1]]
               for j in range(n)]
    row_cols = [[] for _ in range(n)]
    for j, rr in enumerate(rows_of):
        for r in rr:
            row_cols[r].append(j)
    groups = np.full(n, -1, dtype=np.int64)
    order = sorted(range(n), key=lambda j: (-len(rows_of[j]), j))
    for j in order:
        used = {groups[c] for r in rows_of[j] for c in row_cols[r]
                if c != j and groups[c] >= 0}
        g = 0
        while g in used:
            g += 1
        groups[j] = g
    return groups


def make_sparse_jac(k, b, lay):
    """Точный якобиан rhs_full по шаблону (RHS линеен по состоянию).

    Столбцы вычисляются групповыми разностями f(e_j) − f(0); так как
    rhs_full линеен и однороден по y, это точные столбцы оператора.
    """
    from scipy.sparse import csc_matrix
    pattern = jac_pattern_c(lay.lmax)
    csc = pattern.tocsc()
    n = csc.shape[0]
    if n != lay.size:
        raise RuntimeError(f"шаблон якобиана {n} != размер состояния {lay.size}")
    groups = _color_columns(csc)
    ng = int(groups.max()) + 1
    basis = np.zeros((ng, n))
    for g in range(ng):
        basis[g, np.flatnonzero(groups == g)] = 1.0
    pos = [[] for _ in range(ng)]
    rowpos = [[] for _ in range(ng)]
    for j in range(n):
        g = groups[j]
        for p in range(csc.indptr[j], csc.indptr[j + 1]):
            pos[g].append(p)
            rowpos[g].append(csc.indices[p])
    pos = [np.asarray(v, dtype=np.int64) for v in pos]
    rowpos = [np.asarray(v, dtype=np.int64) for v in rowpos]
    indices = csc.indices.copy()
    indptr = csc.indptr.copy()
    nnz = csc.nnz
    zero = np.zeros(n)

    def jac(t, y, *args):
        f0 = rhs_full(t, zero, k, b, lay)
        vals = np.empty(nnz)
        for g in range(ng):
            df = rhs_full(t, basis[g], k, b, lay) - f0
            vals[pos[g]] = df[rowpos[g]]
        return csc_matrix((vals, indices, indptr), shape=(n, n))

    return jac
