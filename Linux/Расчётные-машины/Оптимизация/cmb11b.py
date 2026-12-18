"""Модуль 11b, этап 1: собственная иерархия CMB (TT, TE, EE) в ньютоновской калибровке.

Запускать venv-питоном (нужен scipy; camb — только для сверки):
    /tmp/opencode/venv/bin/python cmb11b.py --test

Переменные (как в CAMB, но ньютоновская калибровка):
    Dg = Delta_g, qg = (4/3) theta_gamma/k, Pg = pi_gamma
    Dc, vc = theta_c/k; Db, vb = theta_b/k
    Dr = Delta_nu, qr = (4/3) theta_nu/k, Pr = pi_nu
    E_l — поляризация; Phi, Psi — метрические потенциалы.
"""
from __future__ import annotations
import argparse, math, os, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, make_interp_spline
from scipy.special import spherical_jn
from scipy.sparse import csc_matrix

RUN = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..",
                                   "Данные-КМВ"))
H0_MPC = None  # no default: set_h0(bg_h(bg)) before any k conversion


def set_h0(h):
    """Set H0_MPC from the background's h; there is no silent default.

    A wrong h shifts k by a few per cent, which moves every zero of the
    transfer functions and silently changes the l of every spike.
    """
    global H0_MPC
    H0_MPC = 100.0 * float(h) / 299792.458
    return H0_MPC


def h0():
    if H0_MPC is None:
        raise RuntimeError(
            "cmb11b.H0_MPC is not set: call "
            "cmb11b.set_h0(cmb11b.bg_h(bg)) for the background used "
            "to compute k")
    return H0_MPC


def bg_h(b):
    """h of a background; the stage-1 Planck npz predates the h key."""
    return float(b.d["h"]) if "h" in b.d.files else 0.6890


LMAX = 120
A_START = 1e-6
A_TC = 1.0 / 20001.0


class _SplitSpline:
    """Пятая степень в глубине таблицы, кубическая на последнем грубом шаге.

    Последний интервал семейного фона (z < 0.001) в 100 раз шире соседних;
    глобальный quintic-сплайн на нём раскачивается.  Кубический сплайн
    локален и на этом хвосте даёт согласованные производные, а quintic
    на рабочем диапазоне — точные первые производные у левого края N0
    (кубический там теряет ~5e-6 в rc' и dlnE).  См. диагностику
    15.12.2026: без этого производные фона расходились с ОДУ до 6e-6.
    """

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


def _family_spline(N, values):
    hi = make_interp_spline(N, values, k=5)
    lo = CubicSpline(N, values)
    return _SplitSpline(hi, lo, N[-2])


class Bg:
    def __init__(self, fn):
        d = np.load(fn)
        self.d = d
        a = d["a"]
        N = np.log(a)
        self.N = N
        self.a = a
        self.Hc = CubicSpline(N, d["H_conf"])
        self.Hp = CubicSpline(N, d["H_phys"])
        self.tau = CubicSpline(N, d["tau"])       # оптическая глубина
        self.eta = CubicSpline(N, d["eta"])       # конформный возраст, H0^-1
        self.g = CubicSpline(N, d["g"])
        self.op = CubicSpline(N, d["opacity"])
        self.rc = CubicSpline(N, d["rho_c"])
        self.rb = CubicSpline(N, d["rho_b"])
        self.rg = CubicSpline(N, d["rho_g"])
        self.rn = CubicSpline(N, d["rho_nu"])
        self.Om = float(d["Om"]); self.Ob = float(d["Ob"])
        self.Og = float(d["Og"]); self.Onu = float(d["Onu"])
        self.Oc = float(d["Oc"])
        self.family = bool(int(d["family"])) if "family" in d.files else False
        self.dc = float(d["dc"]) if "dc" in d.files else 0.0
        self.m_bg = float(d["m_bg"]) if "m_bg" in d.files else 0.0
        self.m_pert = float(d["m_pert"]) if "m_pert" in d.files else self.m_bg
        if self.family:
            # Согласованные производные семейного фона (диагностика
            # 15.12.2026): Hc, rho_c, u, x — split quintic/cubic; dlnE
            # берётся как Hc'/Hc - 1 из того же сплайна, а не из
            # np.gradient в таблице (расходились на 6e-6 у N0).
            self.Hc = _family_spline(N, d["H_conf"])
            self.rc = _family_spline(N, d["rho_c"])
            self.u = _family_spline(N, d["u"])
            self.x = _family_spline(N, d["x"])
            _Hc_deriv = self.Hc.derivative()
            self.dlnE = (lambda _N, _h=_Hc_deriv, _H=self.Hc:
                         float(_h(_N))/float(_H(_N)) - 1.0)
            self.neff = float(d["neff"]) if "neff" in d.files else np.nan
            self.neff_eff = (float(d["neff_eff"]) if "neff_eff" in d.files
                             else np.nan)
            self.eps = float(d["eps"]) if "eps" in d.files else np.nan
        self.zstar = float(d["zstar"]); self.rstar = float(d["rstar"])
        self.rdrag = float(d["rdrag"])
        self.eta0 = float(self.eta(0.0))
        self.tau_today = float(self.tau(0.0))
        # opacity как функция оптической глубины: g = op*exp(-tau)
        tau_a = d["tau"]; op_a = d["opacity"]
        idx = np.argsort(tau_a)
        self.op_tau = CubicSpline(tau_a[idx], op_a[idx])
        self.op1_tau = self.op_tau.derivative(1)
        self.op2_tau = self.op_tau.derivative(2)
        # контроль: g из CAMB против op*exp(-tau)
        tst = np.linspace(0.0, float(tau_a.max()), 500)
        rr = self.op_tau(tst)*np.exp(-tst)
        gg = self.g(np.interp(tst, d["tau"][::-1], N[::-1]))
        m = gg > 1e-3*np.max(gg)
        err = np.max(np.abs(rr[m] - gg[m])/np.abs(gg[m]))
        self.g_err = float(err)

    def at(self, N):
        return dict(Hc=float(self.Hc(N)), Hp=float(self.Hp(N)),
                    g=float(self.g(N)), op=float(self.op(N)),
                    tau=float(self.tau(N)), rc=float(self.rc(N)),
                    rb=float(self.rb(N)), rg=float(self.rg(N)),
                    rn=float(self.rn(N)))

    def vis(self, tau):
        """g and its first two conformal-time derivatives."""
        op = float(self.op_tau(tau)); e = np.exp(-tau)
        op1 = float(self.op1_tau(tau)); op2 = float(self.op2_tau(tau))
        g_eta = op*(op-op1)*e
        g_etaeta = op*(op**2 - 3*op*op1 + op1**2 + op*op2)*e
        return op*e, g_eta, g_etaeta


def polarization_ell2_rhs(k, op, E2, E3, polter):
    return -(k/3.0)*E3 - op*E2 + op*polter


def unpack_tc(y, k, b):
    Dg, qg, Dc, vc, Dr, qr, Pr = y[:7]
    G = y[7:]
    Db = 0.75*Dg
    vb = 0.75*qg
    return Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G


def metric(Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
           rc, rb, rg, rn):
    delta = rg*Dg + rn*Dr + rb*Db + rc*Dc
    q = rg*qg + rn*qr + rb*vb + rc*vc
    Pi = rg*Pg + rn*Pr
    Phi = -a*a*(delta + 3.0*Hc*q/k)/(2.0*k*k)
    Psi = Phi - a*a*Pi/(k*k)
    Phi_p = a*a*q/(2.0*k) - Hc*Psi
    return Phi, Psi, Phi_p, delta, q, Pi


def rhs_tc(N, y, k, b):
    a = np.exp(N); Hc = float(b.Hc(N)); op = float(b.op(N))
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    rb = 3.0*b.Ob*a**-3; rc = 3.0*b.Oc*a**-3
    Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G = unpack_tc(y, k, b)
    Pg = 0.0
    Phi, Psi, Phi_p, delta, q, Pi = metric(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
        rc, rb, rg, rn)
    R = 3.0*rb/(4.0*rg)
    # d/dtau
    dDg = -k*qg + 4*Phi_p
    dqg = k*Dg/(3.0*(1.0+R)) + 4.0*k*Psi/3.0 - R/(1.0+R)*Hc*qg
    dDc = -k*vc + 3*Phi_p
    dvc = k*Psi - Hc*vc
    dDr = -k*qr + 4*Phi_p
    dqr = -2*k*Pr/3.0 + k*Dr/3.0 + 4*k*Psi/3.0
    dPr = -k*(3.0*G[0] - 2.0*qr)/5.0
    dG = np.zeros_like(G)
    # G[0]=G3, ..., G[n-1]=G_{n+2}
    lG = 3 + np.arange(len(G))
    Gm = np.concatenate([[Pr], G[:-1]])
    Gp = np.concatenate([G[1:], [0.0]])
    dG = -k/(2*lG+1.0)*((lG+1.0)*Gp - lG*Gm)
    return np.concatenate([[dDg, dqg, dDc, dvc, dDr, dqr, dPr], dG])/Hc


def initial_tc(k, b):
    a = A_START; Hc = float(b.Hc(np.log(a)))
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    rb = 3.0*b.Ob*a**-3; rc = 3.0*b.Oc*a**-3
    Phi0 = 1.0
    Sig = (4.0/3.0)*(rg+rn) + rb + rc
    v0 = 2.0*k*Phi0*(rg + rn + 0.75*(rb + rc) - k*k/(a*a))/(3.0*Hc*Sig)
    y = np.zeros(7 + (LMAX-2))
    y[0] = -2*Phi0; y[1] = (4.0/3.0)*v0
    y[2] = -1.5*Phi0; y[3] = v0
    y[4] = -2*Phi0; y[5] = (4.0/3.0)*v0
    y[6] = 0.0
    return y


def unpack_full(y, k):
    i = 0
    Dg, qg, Pg = y[i:i+3]; i += 3
    J = y[i:i+LMAX-2]; i += LMAX-2
    Dc, vc, Db, vb = y[i:i+4]; i += 4
    Dr, qr, Pr = y[i:i+3]; i += 3
    G = y[i:i+LMAX-2]; i += LMAX-2
    E = y[i:i+LMAX-1]; i += LMAX-1
    return Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr, G, E


def rhs_full(N, y, k, b):
    a = np.exp(N); Hc = float(b.Hc(N)); op = float(b.op(N))
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    rb = 3.0*b.Ob*a**-3; rc = 3.0*b.Oc*a**-3
    Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr, G, E = unpack_full(y, k)
    Phi, Psi, Phi_p, delta, q, Pi = metric(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
        rc, rb, rg, rn)
    polter = 0.1*Pg + 0.6*E[0]
    # photons
    dDg = -k*qg + 4*Phi_p
    dqg = -2*k*Pg/3.0 + k*Dg/3.0 + 4*k*Psi/3.0 + op*(4*vb/3.0 - qg)
    dPg = -k*(3*J[0] - 2*qg)/5.0 - op*Pg + op*polter
    lJ = 3 + np.arange(LMAX-2)
    Jm = np.concatenate([[Pg], J[:-1]])
    Jp = np.concatenate([J[1:], [0.0]])
    dJ = -k/(2*lJ+1.0)*((lJ+1.0)*Jp - lJ*Jm) - op*J
    # matter
    dDc = -k*vc + 3*Phi_p
    dvc = k*Psi - Hc*vc
    dDb = -k*vb + 3*Phi_p
    dvb = k*Psi + op*(qg - 4*vb/3.0)*rg/rb - Hc*vb
    # neutrinos
    dDr = -k*qr + 4*Phi_p
    dqr = -2*k*Pr/3.0 + k*Dr/3.0 + 4*k*Psi/3.0
    dPr = -k*(3*G[0] - 2*qr)/5.0
    lG = 3 + np.arange(LMAX-2)
    Gm = np.concatenate([[Pr], G[:-1]])
    Gp = np.concatenate([G[1:], [0.0]])
    dG = -k/(2*lG+1.0)*((lG+1.0)*Gp - lG*Gm)
    # polarization
    lE = 2 + np.arange(LMAX-1)
    Em = np.concatenate([[0.0], E[:-1]])
    Ep = np.concatenate([E[1:], [0.0]])
    src = np.zeros(LMAX-1); src[0] = op*polter
    dE = -k/(2*lE+1.0)*((lE+3.0)*(lE-1.0)/(lE+1.0)*Ep - lE*Em) - op*E + src
    dE[0] = polarization_ell2_rhs(k, op, E[0], E[1], polter)
    return np.concatenate([[dDg, dqg, dPg], dJ, [dDc, dvc, dDb, dvb],
                           [dDr, dqr, dPr], dG, dE])/Hc


SQ6 = math.sqrt(6.0)


def unpack_tc_fam(y, k, b):
    Dg, qg, Dc, vc, Dr, qr, Pr = y[:7]
    n = 7 + (LMAX - 2)
    G = y[7:n]
    chi, chip, Phi = y[n], y[n+1], y[n+2]
    Db = 0.75*Dg
    vb = 0.75*qg
    return Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G, chi, chip, Phi


def unpack_full_fam(y, k):
    Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr, G, E = unpack_full(y, k)
    chi, chip, Phi = y[-3], y[-2], y[-1]
    return (Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr, G, E,
            chi, chip, Phi)


def metric_fam(Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
               rc, rb, rg, rn, chi, chip, u, x, E, m_bg, dc, Phi=None):
    """Метрика семейного фона с полем: delta_phi и q_phi учтены явно.

    delta_phi = sqrt(6) E^2 x chi_N + m^2 u chi - 6 E^2 x^2 Psi,
    q_phi     = k phi' chi / a = k E sqrt(6) x chi / a.
    Множитель k обязателен: q в коде — (rho+p) theta/k, а не T^0_i/(i k).
    Член -6 E^2 x^2 Psi решается неявно вместе с уравнением Пуассона.

    В регулярной форме Phi переносится в состоянии (Phi=Phi): ограничение
    Пуассона не делится на 2(k^2 - 3 a^2 E^2 x^2), которое проходит через
    ноль около N=-3.29, а используется как начальное/диагностическое.
    Алгебраическая ветвь Phi=None оставлена только для диагностики:
    на ранних временах она теряет ~8 знаков при сокращении A.
    """
    delta_f = rg*Dg + rn*Dr + rb*Db + rc*Dc
    q_f = rg*qg + rn*qr + rb*vb + rc*vc
    Pi = rg*Pg + rn*Pr
    drho0 = SQ6*E*E*x*chip + m_bg*m_bg*u*chi
    q_phi = k*E*SQ6*x*chi/a
    if Phi is None:
        denom = 2.0*(k*k - 3.0*a*a*E*E*x*x)
        A = (delta_f + drho0 + 3.0*Hc*(q_f + q_phi)/k
             + 6.0*E*E*x*x*a*a*Pi/(k*k))
        Phi = -a*a*A/denom
    Psi = Phi - a*a*Pi/(k*k)
    Phi_p = a*a*(q_f + q_phi)/(2.0*k) - Hc*Psi
    delta = delta_f + drho0 - 6.0*E*E*x*x*Psi
    q = q_f + q_phi
    return Phi, Psi, Phi_p, delta, q, Pi


def field_rhs(chi, chip, Dc, k, a, Hc, E, dlnE, u, x, m_bg, m_pert, dc,
              Oc, Psi, Phi_p, Psi_p):
    """d chi/dN и d chip/dN для связанного поля.

    chi'' + 2H chi' + (k^2 + a^2 m^2) chi =
        phi'(Psi' + 3Phi') - 2 a^2 V' Psi
        - 2 a^2 dc rho_c Psi - dc a^2 rho_c delta_c.
    """
    S = (SQ6*x*(Psi_p + 3.0*Phi_p)/Hc
         - 2.0*m_bg*m_bg*u*Psi/(E*E)
         - 3.0*dc*Oc*Dc
         - 6.0*dc*Oc*Psi)
    dchi = chip
    dchip = (-(3.0 + dlnE)*chip
             - ((k*k + a*a*m_pert*m_pert)/(Hc*Hc))*chi
             + S)
    return dchi, dchip


def rhs_tc_fam(N, y, k, b):
    a = np.exp(N); Hc = float(b.Hc(N)); op = float(b.op(N))
    E = Hc/a
    rc = float(b.rc(N)); rb = 3.0*b.Ob*a**-3
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    u = float(b.u(N)); x = float(b.x(N)); dlnE = float(b.dlnE(N))
    Oc = rc/(3.0*E*E)
    (Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G, chi, chip,
     Phi) = unpack_tc_fam(y, k, b)
    Pg = 0.0
    dPr = -k*(3.0*G[0] - 2.0*qr)/5.0
    Pi = rg*Pg + rn*Pr
    Pi_p = -4.0*Hc*Pi + rn*dPr
    Phi, Psi, Phi_p, delta, q, Pi = metric_fam(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
        rc, rb, rg, rn, chi, chip, u, x, E, b.m_bg, b.dc, Phi=Phi)
    Psi_p = Phi_p - (2.0*a*a*Hc*Pi + a*a*Pi_p)/(k*k)
    dchi, dchip = field_rhs(
        chi, chip, Dc, k, a, Hc, E, dlnE, u, x, b.m_bg, b.m_pert,
        b.dc, Oc, Psi, Phi_p, Psi_p)
    R = 3.0*rb/(4.0*rg)
    dDg = -k*qg + 4*Phi_p
    dqg = k*Dg/(3.0*(1.0+R)) + 4.0*k*Psi/3.0 - R/(1.0+R)*Hc*qg
    dDc = -k*vc + 3*Phi_p + b.dc*Hc*chip
    dvc = k*Psi - Hc*vc + b.dc*k*chi - b.dc*Hc*SQ6*x*vc
    dDr = -k*qr + 4*Phi_p
    dqr = -2*k*Pr/3.0 + k*Dr/3.0 + 4*k*Psi/3.0
    lG = 3 + np.arange(len(G))
    Gm = np.concatenate([[Pr], G[:-1]])
    Gp = np.concatenate([G[1:], [0.0]])
    dG = -k/(2*lG+1.0)*((lG+1.0)*Gp - lG*Gm)
    return np.concatenate([[dDg, dqg, dDc, dvc, dDr, dqr, dPr], dG,
                           [Hc*dchi, Hc*dchip, Phi_p]])/Hc


def phi_constraint_ld(y, k, b, N):
    """Phi из пуассоновского ограничения в longdouble (без сокращения).

    Свободная переносимая Phi не навязывает ограничение в RHS, поэтому
    начальное состояние должно лежать на нём.  Считаем то же выражение,
    что metric_fam(Phi=None), но в longdouble: прямое вычисление в double
    теряет ~8 знаков при сокращении A ~ 5.5e20.
    """
    (Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G, chi, chip,
     _) = unpack_tc_fam(y, k, b)
    a = float(np.exp(N)); Hc = float(b.Hc(N))
    E = Hc/a
    rc = float(b.rc(N)); rb = 3.0*b.Ob*a**-3
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    u = float(b.u(N)); x = float(b.x(N))
    ld = np.longdouble
    a_ld = ld(a); Hc_ld = ld(Hc); E_ld = Hc_ld/a_ld
    rc_ld = ld(rc); rb_ld = 3*ld(b.Ob)*a_ld**-3
    rg_ld = 3*ld(b.Og)*a_ld**-4; rn_ld = 3*ld(b.Onu)*a_ld**-4
    u_ld = ld(u); x_ld = ld(x)
    Dg_ld, qg_ld, Dc_ld, vc_ld = map(ld, (Dg, qg, Dc, vc))
    Db_ld, vb_ld, Dr_ld, qr_ld, Pr_ld = map(ld, (Db, vb, Dr, qr, Pr))
    chi_ld, chip_ld = ld(chi), ld(chip)
    delta_f = (rg_ld*Dg_ld + rn_ld*Dr_ld + rb_ld*Db_ld
               + rc_ld*Dc_ld)
    q_f = (rg_ld*qg_ld + rn_ld*qr_ld + rb_ld*vb_ld + rc_ld*vc_ld)
    Pi = rn_ld*Pr_ld
    drho0 = (ld(SQ6)*E_ld*E_ld*x_ld*chip_ld
             + ld(b.m_bg)**2*u_ld*chi_ld)
    q_phi = ld(k)*E_ld*ld(SQ6)*x_ld*chi_ld/a_ld
    k_ld = ld(k)
    A = (delta_f + drho0 + 3*Hc_ld*(q_f + q_phi)/k_ld
         + 6*E_ld*E_ld*x_ld*x_ld*a_ld*a_ld*Pi/(k_ld*k_ld))
    D = 2*(k_ld*k_ld - 3*a_ld*a_ld*E_ld*E_ld*x_ld*x_ld)
    return float(-a_ld*a_ld*A/D)


def initial_tc_fam(k, b):
    a = A_START; N0 = np.log(a); Hc = float(b.Hc(N0))
    rc = float(b.rc(N0))
    rb = 3.0*b.Ob*a**-3
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    E = Hc/a
    x = float(b.x(N0))
    Phi0 = 1.0
    Sig = (4.0/3.0)*(rg+rn) + rb + rc
    # +3E^2 x^2: the family Poisson denominator is k^2 - 3a^2E^2x^2
    # (metric_fam); без этого члена v0 целил бы в базовый знаменатель.
    # Вычисляем v0 в longdouble и округляем один раз: при сокращении
    # A ~ 5.5e20 в ограничении Пуассона 1 ULP v0 даёт ~1e-8 в Phi_alg.
    ld = np.longdouble
    a_ld = ld(a); Hc_ld = ld(Hc); E_ld = ld(E); x_ld = ld(x)
    rc_ld = ld(rc); rb_ld = ld(rb); rg_ld = ld(rg); rn_ld = ld(rn)
    Sig_ld = (ld(4)/3)*(rg_ld+rn_ld) + rb_ld + rc_ld
    k_ld = ld(k); Phi0_ld = ld(Phi0)
    v0_ld = (2*k_ld*Phi0_ld*(rg_ld + rn_ld
                             + ld(0.75)*(rb_ld + rc_ld)
                             - k_ld*k_ld/(a_ld*a_ld)
                             + 3*E_ld*E_ld*x_ld*x_ld)
             / (3*Hc_ld*Sig_ld))
    v0 = float(v0_ld)
    y = np.zeros(7 + (LMAX-2) + 3)
    y[0] = -2*Phi0; y[1] = (4.0/3.0)*v0
    y[2] = -1.5*Phi0; y[3] = v0
    y[4] = -2*Phi0; y[5] = (4.0/3.0)*v0
    y[6] = 0.0
    # Каноническая конвенция: Phi на старте — из ограничения (а не
    # литерал 1.0).  Старая алгебраическая формулировка тоже давала
    # Phi_alg(y0)=1+O(1e-8); литерал 1.0 нарушал ограничение на 20
    # индексах до ~4e-8 и был бы другой калибровкой амплитуды.
    y[-1] = phi_constraint_ld(y, k, b, N0)
    return y


def state_full_from_tc_fam(y, k, b):
    (Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G, chi, chip,
     Phi) = unpack_tc_fam(y, k, b)
    J = np.zeros(LMAX-2)
    E = np.zeros(LMAX-1)
    return np.concatenate([[Dg, qg, 0.0], J, [Dc, vc, Db, vb],
                           [Dr, qr, Pr], G, E, [chi, chip, Phi]])


def rhs_full_fam(N, y, k, b):
    a = np.exp(N); Hc = float(b.Hc(N)); op = float(b.op(N))
    E = Hc/a
    rc = float(b.rc(N)); rb = 3.0*b.Ob*a**-3
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    u = float(b.u(N)); x = float(b.x(N)); dlnE = float(b.dlnE(N))
    Oc = rc/(3.0*E*E)
    (Dg, qg, Pg, J, Dc, vc, Db, vb, Dr, qr, Pr, G, E_pol,
     chi, chip, Phi) = unpack_full_fam(y, k)
    polter = 0.1*Pg + 0.6*E_pol[0]
    dPg = -k*(3*J[0] - 2*qg)/5.0 - op*Pg + op*polter
    dPr = -k*(3*G[0] - 2*qr)/5.0
    Pi = rg*Pg + rn*Pr
    Pi_p = -4.0*Hc*Pi + rg*dPg + rn*dPr
    Phi, Psi, Phi_p, delta, q, Pi = metric_fam(
        Dg, qg, Dc, vc, Db, vb, Dr, qr, Pg, Pr, k, a, Hc,
        rc, rb, rg, rn, chi, chip, u, x, E, b.m_bg, b.dc, Phi=Phi)
    Psi_p = Phi_p - (2.0*a*a*Hc*Pi + a*a*Pi_p)/(k*k)
    dchi, dchip = field_rhs(
        chi, chip, Dc, k, a, Hc, E, dlnE, u, x, b.m_bg, b.m_pert,
        b.dc, Oc, Psi, Phi_p, Psi_p)
    dDg = -k*qg + 4*Phi_p
    dqg = -2*k*Pg/3.0 + k*Dg/3.0 + 4*k*Psi/3.0 + op*(4*vb/3.0 - qg)
    lJ = 3 + np.arange(LMAX-2)
    Jm = np.concatenate([[Pg], J[:-1]])
    Jp = np.concatenate([J[1:], [0.0]])
    dJ = -k/(2*lJ+1.0)*((lJ+1.0)*Jp - lJ*Jm) - op*J
    dDc = -k*vc + 3*Phi_p + b.dc*Hc*chip
    dvc = k*Psi - Hc*vc + b.dc*k*chi - b.dc*Hc*SQ6*x*vc
    dDb = -k*vb + 3*Phi_p
    dvb = k*Psi + op*(qg - 4*vb/3.0)*rg/rb - Hc*vb
    dDr = -k*qr + 4*Phi_p
    dqr = -2*k*Pr/3.0 + k*Dr/3.0 + 4*k*Psi/3.0
    lG = 3 + np.arange(LMAX-2)
    Gm = np.concatenate([[Pr], G[:-1]])
    Gp = np.concatenate([G[1:], [0.0]])
    dG = -k/(2*lG+1.0)*((lG+1.0)*Gp - lG*Gm)
    lE = 2 + np.arange(LMAX-1)
    Em = np.concatenate([[0.0], E_pol[:-1]])
    Ep = np.concatenate([E_pol[1:], [0.0]])
    src = np.zeros(LMAX-1); src[0] = op*polter
    dE = -k/(2*lE+1.0)*((lE+3.0)*(lE-1.0)/(lE+1.0)*Ep - lE*Em) - op*E_pol + src
    dE[0] = polarization_ell2_rhs(k, op, E_pol[0], E_pol[1], polter)
    return np.concatenate([[dDg, dqg, dPg], dJ, [dDc, dvc, dDb, dvb],
                           [dDr, dqr, dPr], dG, dE,
                           [Hc*dchi, Hc*dchip, Phi_p]])/Hc


# Замороженная матрица численных режимов для фиксированного теста 20 индексов
# (15.12.2026, правило выбора — только сходимость, самый слабый сошедшийся).
# Ключи совпадают с cmb_numtest_fixed20_20261215.py; канонический режим
# выбирается после прогона и записывается в DEFAULT_FAMILY_MODE.
NUMERICAL_MODES = {
    "ref_bdf": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                    full_method="BDF", full_rtol=1e-12, full_atol=1e-15),
    "ref_radau": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                      full_method="Radau", full_rtol=1e-8, full_atol=1e-17),
    "ref_tc_radau": dict(tc_method="Radau", rtol1=1e-12, atol1=1e-18,
                         full_method="BDF", full_rtol=1e-12,
                         full_atol=1e-15),
    "cand_R_tc1e10_a15": dict(tc_method="DOP853", rtol1=1e-10,
                              atol1=1e-14, full_method="Radau",
                              full_rtol=1e-8, full_atol=1e-15),
    "cand_R_tc1e10_a17": dict(tc_method="DOP853", rtol1=1e-10,
                              atol1=1e-14, full_method="Radau",
                              full_rtol=1e-8, full_atol=1e-17),
    "cand_R_tc1e12_a15": dict(tc_method="DOP853", rtol1=1e-12,
                              atol1=1e-18, full_method="Radau",
                              full_rtol=1e-8, full_atol=1e-15),
    "cand_B_tc1e12_a16": dict(tc_method="DOP853", rtol1=1e-12,
                              atol1=1e-18, full_method="BDF",
                              full_rtol=1e-10, full_atol=1e-16),
    "cand_B_tc1e12_5e10_a17": dict(tc_method="DOP853", rtol1=1e-12,
                                   atol1=1e-18, full_method="BDF",
                                   full_rtol=5e-10, full_atol=1e-17),
    "cand_B_tc1e12_a17": dict(tc_method="DOP853", rtol1=1e-12,
                              atol1=1e-18, full_method="BDF",
                              full_rtol=1e-10, full_atol=1e-17),
    "cand_B_tc1e10_a17": dict(tc_method="DOP853", rtol1=1e-10,
                              atol1=1e-14, full_method="BDF",
                              full_rtol=1e-10, full_atol=1e-17),
    # Второй раунд (15.12.2026): изоляция tc при эталонной полной BDF
    # 1e-12/1e-15 и независимая проверка полной стадии более тугой Radau.
    "cand_B2_tc1e9": dict(tc_method="DOP853", rtol1=1e-9,
                          atol1=1e-13, full_method="BDF",
                          full_rtol=1e-12, full_atol=1e-15),
    "cand_B2_tc1e10": dict(tc_method="DOP853", rtol1=1e-10,
                           atol1=1e-14, full_method="BDF",
                           full_rtol=1e-12, full_atol=1e-15),
    "cand_B2_tc1e11": dict(tc_method="DOP853", rtol1=1e-11,
                           atol1=1e-16, full_method="BDF",
                           full_rtol=1e-12, full_atol=1e-15),
    "ref_R9": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                   full_method="Radau", full_rtol=1e-9, full_atol=1e-17),
    "ref_R10": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                    full_method="Radau", full_rtol=1e-10, full_atol=1e-17),
    # Третий раунд (15.12.2026): 2266 показал, что полная BDF 1e-12/1e-15
    # и Radau 1e-8 недоразрешают EH(l=2) на 6,2e-8; Radau 1e-9 и 1e-10
    # совпадают до 1e-10.  Проверяем более тугую BDF и tc при Radau 1e-9.
    "cand_R9_tc1e10": dict(tc_method="DOP853", rtol1=1e-10,
                           atol1=1e-14, full_method="Radau",
                           full_rtol=1e-9, full_atol=1e-17),
    "cand_R9_tc1e11": dict(tc_method="DOP853", rtol1=1e-11,
                           atol1=1e-16, full_method="Radau",
                           full_rtol=1e-9, full_atol=1e-17),
    "cand_B3_tc1e12_a16": dict(tc_method="DOP853", rtol1=1e-12,
                               atol1=1e-18, full_method="BDF",
                               full_rtol=1e-13, full_atol=1e-16),
    "cand_B4_tc1e12_a17": dict(tc_method="DOP853", rtol1=1e-12,
                               atol1=1e-18, full_method="BDF",
                               full_rtol=1e-14, full_atol=1e-17),
}
# Выбран 16.12.2026 по фиксированному тесту 20 индексов (третий раунд):
# Radau 1e-9/1e-17, tc DOP853 1e-11/1e-16; разреженный якобиан
# (--jac-sparse) включён по умолчанию.  Самый слабый сошедшийся режим:
# TH <= 4,07e-9, EH <= 1,63e-10, PH <= 5,46e-11 относительно ref_R10.
DEFAULT_FAMILY_MODE = "cand_R9_tc1e11"


def jac_pattern(lmax, extra=0):
    """Разреженность rhs_full: плотные столбцы метрики + тридиагонали.

    Состояние: [Dg,qg,Pg, J(3..lmax), Dc,vc,Db,vb, Dr,qr,Pr, G(3..lmax),
    E(2..lmax)] и, у семейного фона (extra=3), [chi,chip,Phi] в конце.
    Phi, Psi, Phi_p зависят ровно от Dg,qg,Dc,vc,Db,vb,Dr,qr,Pg,Pr, а у
    семьи ещё от chi,chip,Phi — это 10+extra столбцов, плотных по всем
    строкам.  Последние extra строк (dchi, dchip, dPhi) плотны по всем
    столбцам: dchip зависит от E[0] через Psi_p (Pi_p -> dPg -> polter),
    dchi = chip, а dPhi — от q_f и Phi.  J/G/E связаны только с соседями
    по l.
    """
    n = 3 + (lmax - 2) + 4 + 3 + (lmax - 2) + (lmax - 1) + extra
    j0 = 3
    jend = j0 + (lmax - 2)
    d0 = jend
    g0 = d0 + 7
    gend = g0 + (lmax - 2)
    e0 = gend
    rows = []
    cols = []
    idx = np.arange(n)
    border = np.concatenate([np.arange(3), np.arange(d0, d0 + 7),
                             np.arange(n - extra, n)])
    rows.append(np.repeat(idx, len(border)))
    cols.append(np.tile(border, n))
    if extra:
        tail = np.arange(n - extra, n)
        rows.append(np.repeat(tail, n))
        cols.append(np.tile(idx, extra))

    def tri(a, b):
        ii = np.arange(a, b)
        for d in (-1, 0, 1):
            jj = ii + d
            m = (jj >= a) & (jj < b)
            rows.append(ii[m])
            cols.append(jj[m])

    tri(j0, jend)
    tri(g0, gend)
    tri(e0, n - extra)
    # Три одиночные связи вне блоков: dPg зависит от J0 и E0 (поляризация
    # в polter), dPr — от G0.  Без них шаблон не является надмножеством
    # истинного якобиана (Newton сходится, но медленнее и негарантированно).
    pairs = [(2, j0), (2, e0), (d0 + 6, g0)]
    rows.append(np.array([p[0] for p in pairs]))
    cols.append(np.array([p[1] for p in pairs]))
    r = np.concatenate(rows)
    c = np.concatenate(cols)
    return csc_matrix((np.ones(len(r)), (r, c)), shape=(n, n))


def jac_pattern_family(lmax):
    """Точный структурный шаблон якобиана rhs_full_fam (extra=3).

    Старый jac_pattern() — заведомо плотное надмножество: он объявляет
    последние три строки (dchi, dchip, dPhi) плотными по всем столбцам.
    Для scipy Radau это означало 368 групп раскраски и, хуже, адаптивный
    num_jac раздувал шаг для структурно нулевых столбцов Db (и Dc при
    dc=0) до inf/NaN.  Здесь выписаны только реальные зависимости,
    следующие из rhs_full_fam: 13 групп, все структурные нули остаются
    нулями и не участвуют в выборе шага конечных разностей.

    Шаблон — надмножество истинного якобиана для любого фона семейства
    (в частности, dc-связи включены всегда; при dc=0 они просто дают
    нулевые столбцы).  Проверяется тестом diag_dc000_idx131_*.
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

    # Phi_p зависит от q_f (qg,qr,vb,vc), q_phi (chi), Phi и Pi (Pg,Pr).
    dep_phip = [qg, qr, vb, vc, chi, Phi, Pg, Pr]
    # Pi_p добавляет dPg (J0,qg,Pg,E0) и dPr (G0,qr).
    dep_psip = dep_phip + [J0, E0, G0]
    # dchip = ... + S(Psi_p, Phi_p, Psi, Dc) + chip, chi.
    dep_dchip = dep_psip + [chip, chi, Dc]

    add(Dg, dep_phip + [qg])
    add(qg, [Dg, qg, Pg, Pr, Phi, vb])
    add(Pg, [J0, qg, Pg, E0])
    for k in range(nJ):
        row = J0 + k
        add(row, [row])
        add(row, [Pg] if k == 0 else [J0 + k - 1])
        if k < nJ - 1:
            add(row, [J0 + k + 1])
    add(Dc, dep_phip + [vc, chip])
    add(vc, [Phi, Pg, Pr, vc, chi])
    add(Db, dep_phip + [vb])
    add(vb, [Phi, Pg, Pr, qg, vb])
    add(Dr, dep_phip + [qr])
    add(qr, [Pr, Dr, Phi, Pg])
    add(Pr, [G0, qr])
    for k in range(nJ):
        row = G0 + k
        add(row, [row])
        add(row, [Pr] if k == 0 else [G0 + k - 1])
        if k < nJ - 1:
            add(row, [G0 + k + 1])
    # E_l: l=2 переписан поляризационным уравнением, l>=3 — тридиагональ.
    add(E0, [Pg, E0, E0 + 1])
    for k in range(1, nE):
        row = E0 + k
        add(row, [E0 + k - 1, row])
        if k < nE - 1:
            add(row, [E0 + k + 1])
    add(chi, [chip])
    add(chip, dep_dchip)
    add(Phi, dep_phip)

    pairs = sorted(set(zip(rows, cols)))
    rr = np.array([p[0] for p in pairs], dtype=np.int64)
    cc = np.array([p[1] for p in pairs], dtype=np.int64)
    return csc_matrix((np.ones(len(rr)), (rr, cc)), shape=(n, n))


def _column_groups(pattern):
    """Жадная раскраска столбцов по непересекающимся строкам.

    Детерминированная замена scipy.optimize._numdiff.group_columns:
    столбцы одного цвета не имеют общих ненулевых строк, поэтому один
    вызов RHS на сумму единичных столбцов даёт все столбцы группы.
    """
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


def make_sparse_family_jac(k, b, pattern):
    """Явный разреженный якобиан rhs_full_fam по шаблону.

    rhs_full_fam линеен по состоянию, поэтому столбцы можно считать
    групповыми конечными разностями с фиксированным единичным возмущением:
    f(t, e_group) - f(t, 0).  Это устраняет адаптивный num_jac scipy,
    который на структурно нулевых столбцах (Db, а при dc=0 ещё и Dc)
    бесконечно увеличивал factor и получал inf/NaN в LU-факторизации.
    Допуски интегратора и сам RHS не меняются.
    """
    csc = pattern.tocsc()
    n = csc.shape[0]
    groups = _column_groups(csc)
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
        f0 = rhs_full_fam(t, zero, k, b)
        vals = np.empty(nnz)
        for g in range(ng):
            df = rhs_full_fam(t, basis[g], k, b) - f0
            vals[pos[g]] = df[rowpos[g]]
        return csc_matrix((vals, indices, indptr), shape=(n, n))

    return jac


def solve_k_fam(k, b, N=None, verbose=False, stats=None,
                rtol1=1e-10, atol1=1e-14,
                tc_method="DOP853", full_method="Radau",
                full_rtol=1e-8, full_atol=1e-12,
                jac_sparsity=None):
    if N is None:
        N = make_grid()
    N = np.asarray(N, dtype=float)
    N0 = np.log(A_START); Ntc = np.log(A_TC)
    y0 = initial_tc_fam(k, b)
    t0 = time.time()
    eval_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    s1 = solve_ivp(rhs_tc_fam, (N0, Ntc), y0, method=tc_method,
                   rtol=rtol1, atol=atol1, t_eval=eval_tc, args=(k, b))
    if not s1.success:
        raise RuntimeError("tc: " + s1.message)
    y1 = state_full_from_tc_fam(s1.y[:, -1], k, b)
    eval_full = np.unique(np.concatenate(
        ([Ntc], N[(N > Ntc) & (N < 0.0)], [0.0])))
    kw = {}
    if jac_sparsity is not None:
        if full_method not in ("Radau", "BDF"):
            raise ValueError("явный разреженный якобиан требует Radau или BDF")
        # Не передаём jac_sparsity в scipy: его num_jac адаптивно раздувает
        # шаг для структурно нулевых столбцов (Db, Dc при dc=0) до inf/NaN.
        # Явный линейный якобиан по точному шаблону делает то же самое
        # математически, но без этой численной патологии.
        kw["jac"] = make_sparse_family_jac(
            k, b, jac_pattern_family(LMAX))
    s2 = solve_ivp(rhs_full_fam, (Ntc, 0.0), y1, method=full_method,
                   rtol=full_rtol, atol=full_atol, t_eval=eval_full,
                   args=(k, b), **kw)
    if not s2.success:
        raise RuntimeError("full: " + s2.message)
    Nsol = np.concatenate([s1.t, s2.t[1:]])
    Ytc = np.column_stack([
        state_full_from_tc_fam(s1.y[:, i], k, b) for i in range(s1.y.shape[1])
    ])
    Ysol = np.concatenate([Ytc, s2.y[:, 1:]], axis=1)
    idx = np.searchsorted(Nsol, N)
    if np.any(idx >= len(Nsol)) or not np.allclose(
            Nsol[idx], N, rtol=0.0, atol=2e-13):
        raise RuntimeError("ODE output grid does not match source grid")
    Y = Ysol[:, idx]
    if stats is not None:
        stats["nfev_tc"] = int(s1.nfev)
        stats["nfev_full"] = int(s2.nfev)
    if verbose:
        print(f"  k={k:.5f} H0: tc {s1.nfev} f, full {s2.nfev} f, "
              f"{time.time()-t0:.2f} s")
    return Y


def state_full_from_tc(y, k, b):
    Dg, qg, Dc, vc, Db, vb, Dr, qr, Pr, G = unpack_tc(y, k, b)
    J = np.zeros(LMAX-2)
    E = np.zeros(LMAX-1)
    return np.concatenate([[Dg, qg, 0.0], J, [Dc, vc, Db, vb],
                           [Dr, qr, Pr], G, E])


def solve_k(k, b, N=None, verbose=False, stats=None,
            rtol1=1e-10, atol1=1e-14,
            numerical_mode=None, tc_method=None, full_method=None,
            full_rtol=None, full_atol=None, jac_sparsity=None):
    if getattr(b, "family", False):
        if numerical_mode is None:
            numerical_mode = DEFAULT_FAMILY_MODE
        if numerical_mode is not None:
            if numerical_mode not in NUMERICAL_MODES:
                raise ValueError(f"неизвестный численный режим {numerical_mode!r}")
            cfg = dict(NUMERICAL_MODES[numerical_mode])
            return solve_k_fam(k, b, N, verbose, stats=stats,
                               jac_sparsity=jac_sparsity, **cfg)
        if tc_method is None:
            tc_method = "DOP853"
        if full_method is None:
            full_method = "Radau"
        if full_rtol is None:
            full_rtol = 1e-8
        if full_atol is None:
            full_atol = 1e-12
        return solve_k_fam(k, b, N, verbose, stats=stats,
                           rtol1=rtol1, atol1=atol1,
                           tc_method=tc_method, full_method=full_method,
                           full_rtol=full_rtol, full_atol=full_atol,
                           jac_sparsity=jac_sparsity)
    if N is None:
        N = make_grid()
    N = np.asarray(N, dtype=float)
    N0 = np.log(A_START); Ntc = np.log(A_TC)
    y0 = initial_tc(k, b)
    t0 = time.time()
    eval_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    s1 = solve_ivp(rhs_tc, (N0, Ntc), y0, method="DOP853",
                   rtol=rtol1, atol=atol1, t_eval=eval_tc, args=(k, b))
    if not s1.success:
        raise RuntimeError("tc: " + s1.message)
    y1 = state_full_from_tc(s1.y[:, -1], k, b)
    eval_full = np.unique(np.concatenate(
        ([Ntc], N[(N > Ntc) & (N < 0.0)], [0.0])))
    s2 = solve_ivp(rhs_full, (Ntc, 0.0), y1, method="Radau",
                   rtol=1e-8, atol=1e-12, t_eval=eval_full, args=(k, b))
    if not s2.success:
        raise RuntimeError("full: " + s2.message)
    Nsol = np.concatenate([s1.t, s2.t[1:]])
    Ytc = np.column_stack([
        state_full_from_tc(s1.y[:, i], k, b) for i in range(s1.y.shape[1])
    ])
    Ysol = np.concatenate([Ytc, s2.y[:, 1:]], axis=1)
    idx = np.searchsorted(Nsol, N)
    if np.any(idx >= len(Nsol)) or not np.allclose(
            Nsol[idx], N, rtol=0.0, atol=2e-13):
        raise RuntimeError("ODE output grid does not match source grid")
    Y = Ysol[:, idx]
    if stats is not None:
        stats["nfev_tc"] = int(s1.nfev)
        stats["nfev_full"] = int(s2.nfev)
    if verbose:
        print(f"  k={k:.5f} H0: tc {s1.nfev} f, full {s2.nfev} f, "
              f"{time.time()-t0:.2f} s")
    return Y


def make_grid(nrec=2200):
    z1 = np.geomspace(1.0/A_START - 1.0, 1700.0, 100)
    z2 = np.linspace(1700.0, 600.0, nrec)
    z3 = np.geomspace(600.0, 1e-3, 200)
    z = np.unique(np.concatenate([z1, z2, z3]))
    N = np.sort(-np.log1p(z))
    N[0] = np.log(A_START)
    return N


def source_grid_fam(k, Y, b, N):
    """S_T(k, eta) на семейной сетке с полем (N=ln a по возрастанию)."""
    a = np.exp(N)
    Hc = np.array([b.Hc(n) for n in N])
    eta = np.array([b.eta(n) for n in N])
    tau = np.array([b.tau(n) for n in N])
    op = np.array([b.op(n) for n in N])
    g = np.empty_like(N); g1 = np.empty_like(N); g2 = np.empty_like(N)
    for i, t in enumerate(tau):
        g[i], g1[i], g2[i] = b.vis(t)
    Dg = Y[0]; qg = Y[1]; Pg = Y[2]
    i = 3
    J0 = Y[i]; i += LMAX-2
    Dc = Y[i]; vc = Y[i+1]; Db = Y[i+2]; vb = Y[i+3]; i += 4
    Dr = Y[i]; qr = Y[i+1]; Pr = Y[i+2]; i += 3
    G0 = Y[i]; i += LMAX-2
    E0 = Y[i]; E1 = Y[i+1]; E2 = Y[i+2]
    chi = Y[-3]; chip = Y[-2]; Phi = Y[-1]
    E = Hc/a
    rc = np.array([b.rc(n) for n in N])
    rb = 3.0*b.Ob*a**-3
    rg = 3.0*b.Og*a**-4; rn = 3.0*b.Onu*a**-4
    u = np.array([b.u(n) for n in N])
    x = np.array([b.x(n) for n in N])
    delta_f = rg*Dg + rn*Dr + rb*Db + rc*Dc
    q_f = rg*qg + rn*qr + rb*vb + rc*vc
    Pi = rg*Pg + rn*Pr
    drho0 = SQ6*E*E*x*chip + b.m_bg*b.m_bg*u*chi
    q_phi = k*E*SQ6*x*chi/a
    Psi = Phi - a*a*Pi/(k*k)
    Phi_p = a*a*(q_f+q_phi)/(2.0*k) - Hc*Psi
    delta = delta_f + drho0 - 6.0*E*E*x*x*Psi
    q = q_f + q_phi
    polter = 0.1*Pg + 0.6*E0
    dPg = -k*(3*J0 - 2*qg)/5.0 - op*Pg + op*polter
    dPr = -k*(3*G0 - 2*qr)/5.0
    dE0 = polarization_ell2_rhs(k, op, E0, E1, polter)
    dvb = k*Psi + op*(qg - 4*vb/3.0)*rg/rb - Hc*vb
    Pi_p = -4*Hc*Pi + rg*dPg + rn*dPr
    Psi_p = Phi_p - (2*a*a*Hc*Pi + a*a*Pi_p)/k**2
    polter_p = 0.1*dPg + 0.6*dE0
    polter_pp = np.gradient(polter_p, eta)
    monopole = g*(Dg/4.0 + Psi)
    isw = np.exp(-tau)*(Phi_p + Psi_p)
    doppler = (g1*vb + g*dvb)/k
    quad = (5.0/8.0)*(g*polter + 3.0*(g2*polter + 2*g1*polter_p
                                        + g*polter_pp)/k**2)
    return dict(N=N, eta=eta, eta0=b.eta0, tau=tau, g=g,
                S=monopole+isw+doppler+quad,
                mono=monopole, isw=isw, dop=doppler, quad=quad,
                Dg=Dg, qg=qg, Pg=Pg, Phi=Phi, Psi=Psi, polter=polter,
                delta=delta, q=q, chi=chi)


def source_grid(k, Y, b, N):
    """S_T(k, eta) на сетке N=ln a (по возрастанию)."""
    if getattr(b, "family", False):
        return source_grid_fam(k, Y, b, N)
    a = np.exp(N)
    Hc = np.array([b.Hc(n) for n in N])
    eta = np.array([b.eta(n) for n in N])
    tau = np.array([b.tau(n) for n in N])
    op = np.array([b.op(n) for n in N])
    g = np.empty_like(N); g1 = np.empty_like(N); g2 = np.empty_like(N)
    for i, t in enumerate(tau):
        g[i], g1[i], g2[i] = b.vis(t)
    Dg = Y[0]; qg = Y[1]; Pg = Y[2]
    i = 3
    J0 = Y[i]; i += LMAX-2
    Dc = Y[i]; vc = Y[i+1]; Db = Y[i+2]; vb = Y[i+3]; i += 4
    Dr = Y[i]; qr = Y[i+1]; Pr = Y[i+2]; i += 3
    G0 = Y[i]; i += LMAX-2
    E0 = Y[i]; E1 = Y[i+1]; E2 = Y[i+2]
    rc = 3*b.Oc*a**-3; rb = 3*b.Ob*a**-3
    rg = 3*b.Og*a**-4; rn = 3*b.Onu*a**-4
    delta = rg*Dg + rn*Dr + rb*Db + rc*Dc
    q = rg*qg + rn*qr + rb*vb + rc*vc
    Pi = rg*Pg + rn*Pr
    Phi = -a*a*(delta + 3.0*Hc*q/k)/(2.0*k*k)
    Psi = Phi - a*a*Pi/(k*k)
    Phi_p = a*a*q/(2.0*k) - Hc*Psi
    polter = 0.1*Pg + 0.6*E0
    dPg = -k*(3*J0 - 2*qg)/5.0 - op*Pg + op*polter
    dPr = -k*(3*G0 - 2*qr)/5.0
    dE0 = polarization_ell2_rhs(k, op, E0, E1, polter)
    dvb = k*Psi + op*(qg - 4*vb/3.0)*rg/rb - Hc*vb
    Pi_p = -4*Hc*Pi + rg*dPg + rn*dPr
    Psi_p = Phi_p - (2*a*a*Hc*Pi + a*a*Pi_p)/k**2
    polter_p = 0.1*dPg + 0.6*dE0
    polter_pp = np.gradient(polter_p, eta)
    monopole = g*(Dg/4.0 + Psi)
    isw = np.exp(-tau)*(Phi_p + Psi_p)
    doppler = (g1*vb + g*dvb)/k
    quad = (5.0/8.0)*(g*polter + 3.0*(g2*polter + 2*g1*polter_p
                                        + g*polter_pp)/k**2)
    return dict(N=N, eta=eta, eta0=b.eta0, tau=tau, g=g, S=monopole+isw+doppler+quad,
                mono=monopole, isw=isw, dop=doppler, quad=quad,
                Dg=Dg, qg=qg, Pg=Pg, Phi=Phi, Psi=Psi, polter=polter)


def theta_l(s, lmax, k):
    """Theta_l(k) = int S(eta) j_l(k(eta0-eta)) deta; k в H0-единицах."""
    eta = s["eta"]; S = s["S"]
    chi = s["eta0"] - eta
    w = np.zeros_like(eta)
    w[1:-1] = 0.5*(eta[2:] - eta[:-2])
    w[0] = 0.5*(eta[1] - eta[0]); w[-1] = 0.5*(eta[-1] - eta[-2])
    x = k*chi
    ls = np.arange(2, lmax+1)
    J = spherical_jn(ls[:, None], x[None, :])
    return J @ (S*w)


def theta_l_uniform(s, lmax, k, n_uniform=20000, chunk=64):
    """Theta_l on a uniform chi grid — the projection validated in step 0.

    The ODE-grid trapezoid in theta_l() leaves a ~30% residual because the
    source grid is not uniform in chi.  Here S(chi) is splined onto
    n_uniform equally spaced chi points and integrated with trapezoid
    weights (see report_step0_kscan_20261205.md).  k is in H0 units.
    l is processed in chunks to bound memory at lmax = 1500.
    """
    chi = np.asarray(s["eta0"] - s["eta"])
    order = np.argsort(chi)
    chi = chi[order]
    S = np.asarray(s["S"])[order]
    cu = np.linspace(chi[0], chi[-1], n_uniform)
    Su = CubicSpline(chi, S)(cu)
    w = np.zeros_like(cu)
    w[1:-1] = 0.5*(cu[2:] - cu[:-2])
    w[0] = 0.5*(cu[1] - cu[0]); w[-1] = 0.5*(cu[-1] - cu[-2])
    f = Su*w
    x = k*cu
    ls = np.arange(2, lmax+1)
    out = np.empty(len(ls))
    for start in range(0, len(ls), chunk):
        part = ls[start:start+chunk]
        J = spherical_jn(part[:, None].astype(float), x[None, :])
        out[start:start+len(part)] = J @ f
    return out


def E_l_uniform(s, lmax, k, n_uniform=20000, chunk=64):
    """E_l(k): reduced E transfer in the CAMB convention.

    E_l = int (15/8) g(eta) polter(eta) j_l(k chi) / (k chi)^2 dchi,
    chi = eta0 - eta.  CAMB stores exactly this reduced transfer in
    delta_p_l_k[1]; the sqrt((l+2)!/(l-2)!) factor is applied only when
    forming C_l^EE.  k is in H0 units.  l is processed in chunks.
    """
    chi = np.asarray(s["eta0"] - s["eta"])
    order = np.argsort(chi)
    chi = chi[order]
    src = (np.asarray(s["g"])[order]
           * np.asarray(s["polter"])[order])
    cu = np.linspace(chi[0], chi[-1], n_uniform)
    src_u = CubicSpline(chi, src)(cu)
    w = np.zeros_like(cu)
    w[1:-1] = 0.5*(cu[2:] - cu[:-2])
    w[0] = 0.5*(cu[1] - cu[0]); w[-1] = 0.5*(cu[-1] - cu[-2])
    x = k*cu
    f = src_u*w*(15.0/8.0)/(x*x)
    ls = np.arange(2, lmax+1)
    out = np.empty(len(ls))
    for start in range(0, len(ls), chunk):
        part = ls[start:start+chunk]
        J = spherical_jn(part[:, None].astype(float), x[None, :])
        out[start:start+len(part)] = J @ f
    return out


def weyl_from_profile(chi, phi_w, ls, k, chi_rec, n_uniform=10000, n_log=400,
                      chi_split=None, chunk=64):
    """Проекция Delta_phi(k,l) по заданному профилю Phi_W(chi).

    Ядро то же, что в weyl_l_uniform: интеграл от 0 до chi_rec с весом
    -2 (chi_rec-chi)/(chi_rec chi) и j_l(k chi).  Вынесено отдельно, чтобы
    проверять проекцию на чужом профиле (CAMB) и не дублировать код.
    """
    chi_s = np.asarray(chi, dtype=float)
    phi_s = np.asarray(phi_w, dtype=float)
    order = np.argsort(chi_s)
    chi_s = chi_s[order]
    phi_s = phi_s[order]
    chi_lo = float(chi_s[0])
    n_hi = n_uniform - n_log + 1
    if n_hi < 8:
        raise RuntimeError("weyl: n_uniform too small")
    dln = np.log(1000.0)/(n_log - 1.0)
    # Самосогласованный шов: шаг лог-сетки в точке стыка равен шагу
    # равномерной, chi_split*dln = (chi_rec-chi_split)/(n_hi-1).  Иначе
    # вес стыкового узла O(h) и сходимость по n_uniform падает до 1/n
    # (измерено: 1,4e-3 при n=10k, l=2, k=0.3 на синтетическом профиле).
    if chi_split is None:
        chi_split = chi_rec/(dln*(n_hi - 1) + 1.0)
        chi_split = min(chi_split, 0.5*chi_rec)
        chi_split = max(chi_split, chi_lo*1.001)
    keep = (chi_s >= chi_lo) & (chi_s <= chi_rec)
    if keep.sum() < 4:
        raise RuntimeError("weyl: too few source nodes inside chi_rec")
    sp = CubicSpline(chi_s[keep], phi_s[keep])
    # Непрерывная сетка: chi_split входит в лог-часть, равномерная
    # начинается со следующего узла.  Иначе интервал между последним
    # лог-узлом и chi_split выпадает из весов трапеций (шов ~2e-5 по chi
    # при chi_split=1.1e-3 давал до 3% в Delta_phi при k=0.3, l=2).
    cu = np.concatenate([
        np.geomspace(chi_split*1e-3, chi_split, n_log),
        np.linspace(chi_split, chi_rec, n_hi)[1:]])
    pw = sp(np.clip(cu, chi_lo, chi_rec))
    src = -2.0*(chi_rec - cu)/(chi_rec*cu)*pw
    w = np.zeros_like(cu)
    w[1:-1] = 0.5*(cu[2:] - cu[:-2])
    w[0] = 0.5*(cu[1] - cu[0]); w[-1] = 0.5*(cu[-1] - cu[-2])
    f = src*w
    x = k*cu
    ls = np.asarray(ls, dtype=float)
    out = np.empty(len(ls))
    for start in range(0, len(ls), chunk):
        part = ls[start:start+chunk]
        J = spherical_jn(part[:, None], x[None, :])
        out[start:start+len(part)] = J @ f
    return out


def weyl_l_uniform(s, lmax, k, n_uniform=10000, n_log=400, chi_split=None,
                   chunk=64):
    """Delta_phi(k,l): линзионный потенциал из Weyl-переноса.

        Delta_phi(l) = -2 int_0^chi_rec dchi (chi_rec-chi)/(chi_rec chi)
                       Phi_W(k,chi) j_l(k chi),
        Phi_W = (Phi + Psi)/2, chi = eta0 - eta.

    Интеграл обрывается на chi_rec — расстоянии до пика видимости: за ним
    источника нет (формула дала бы там смену знака).  Множитель ``-2`` и
    обрыв на chi_rec взяты из CAMB (equations.f90, SourceNum=3):
    ``-2*phi*f_K(tau-tau_maxvis)/(f_K(tau0-tau_maxvis)*ang_dist)``.

    При chi < chi_split узлы ставятся логарифмически: равномерная сетка
    не разрешает множитель 1/chi у нуля.  Стык самосогласован по шагу:
    chi_split*ln(1000)/(n_log-1) = (chi_rec-chi_split)/(n_uniform-n_log).
    Phi_W берётся сплайном по узлам профиля (зажим только ниже первого
    узла).  Сетка непрерывна: chi_split принадлежит лог-части,
    равномерная начинается со следующего узла, веса трапеций считаются
    по объединённой сетке.  k в H0-единицах.
    """
    eta = np.asarray(s["eta"], dtype=float)
    g = np.asarray(s["g"], dtype=float)
    chi = s["eta0"] - eta
    chi_rec = float(chi[int(np.argmax(g))])
    phi_w = 0.5*(np.asarray(s["Phi"], dtype=float)
                 + np.asarray(s["Psi"], dtype=float))
    return weyl_from_profile(chi, phi_w, np.arange(2, lmax + 1), k, chi_rec,
                             n_uniform=n_uniform, n_log=n_log,
                             chi_split=chi_split, chunk=chunk)


def transfer_test(k_mpc=0.02, lmax=1500):
    b = Bg(os.path.join(RUN, "cmb_bg_stage1_planck.npz"))
    set_h0(bg_h(b))
    k = k_mpc / h0()
    print(f"k = {k_mpc} Mpc^-1 = {k:.3f} H0, lmax={lmax}")
    N = make_grid()
    Y = solve_k(k, b, N, verbose=True)
    s = source_grid(k, Y, b, N)
    th = theta_l(s, lmax, k)
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200, tau=0.054,
                    mnu=0.0, num_massive_neutrinos=0)
    from camb.initialpower import InitialPowerLaw
    p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    p.set_for_lmax(2500, lens_potential_accuracy=1)
    r = camb.get_results(p)
    data = r.get_cmb_transfer_data("scalar")
    print("q range:", data.q[0], data.q[-1], "nq=", len(data.q))
    iq = int(np.argmin(np.abs(data.q - k_mpc)))
    print("q выбрано:", data.q[iq])
    Ls = np.asarray(data.L, dtype=int)
    dl = data.delta_p_l_k[0, :, iq]
    sel = (Ls >= 2) & (Ls <= lmax)
    Ls = Ls[sel]; dl = dl[sel]
    th_at = th[Ls-2]
    rat = th_at/dl
    print(" l      Theta_наш     Delta_CAMB     ratio")
    for i in np.linspace(0, len(Ls)-1, min(25, len(Ls))).astype(int):
        print(f"{Ls[i]:5d} {th_at[i]: .5e} {dl[i]: .5e} {rat[i]: .5f}")
    m = np.abs(dl) > 0.05*np.max(np.abs(dl))
    print(f"ratio при |Delta|>5% max: медиана {np.median(rat[m]):.5f}, "
          f"разброс {np.std(rat[m])/abs(np.median(rat[m])):.2e}")
    return s, th, dl, rat


def test(k_mpc=0.02):
    b = Bg(os.path.join(RUN, "cmb_bg_stage1_planck.npz"))
    set_h0(bg_h(b))
    k = k_mpc / h0()
    print(f"фон: z*={b.zstar:.2f}, r*={b.rstar:.3f}, eta0={b.eta0:.4f}, "
          f"g-err={b.g_err:.2e}, k={k:.3f} H0")
    N = make_grid()
    Y = solve_k(k, b, N, verbose=True)
    s = source_grid(k, Y, b, N)
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200, tau=0.054,
                    mnu=0.0, num_massive_neutrinos=0)
    from camb.initialpower import InitialPowerLaw
    p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    p.set_for_lmax(2500, lens_potential_accuracy=1)
    r = camb.get_results(p)
    eta = s["eta"] / h0()
    out = r.get_time_evolution(np.array([k_mpc]), eta,
                               vars=["T_source", "Weyl"])
    ts = out[0, :, 0]; wy = out[0, :, 1]
    z = 1.0/np.exp(s["N"]) - 1.0
    print("\n z        g        S_наш       T_CAMB      ratio")
    idx = np.where((z < 2000) & (z > 300))[0]
    for i in idx[::max(1, len(idx)//22)]:
        print(f"{z[i]:7.1f} {s['g'][i]:9.3e} {s['S'][i]: .6e} "
              f"{ts[i]: .6e} {s['S'][i]/ts[i] if ts[i] != 0 else np.nan: .4f}")
    sel = s["g"] > 0.02*np.max(s["g"])
    ratio = s["S"][sel]/ts[sel]
    print(f"\nS/T при g>2%: медиана {np.median(ratio):.6f}, "
          f"разброс {np.std(ratio)/abs(np.median(ratio)):.2e}")
    sel2 = (z < 2000) & (z > 100)
    rw = (s["Phi"]+s["Psi"])[sel2]/wy[sel2]
    print(f"(Phi+Psi)/Weyl: медиана {np.median(rw):.6f}, "
          f"разброс {np.std(rw)/abs(np.median(rw)):.2e}")
    return b, s, ts, wy


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--transfer", action="store_true")
    ap.add_argument("--k", type=float, default=0.02)
    a = ap.parse_args()
    if a.test:
        test(a.k)
    if a.transfer:
        transfer_test(a.k)
