
"""
РИККАТИ-МАШИНА (основная, этап 3). Восстановлена и валидирована 01.12.2026.
НЕ УДАЛЯТЬ. Спецификация: machines_anchors.json (protected/).
u' = Q - P*u - u^2; E' = -P*E; D = exp(int u dN), N = ln a.
P = 2 + dlnH/dN; Q = 1.5*Om_m(a).
Init: Мészáros D ~ 1+1.5*beta, beta = a/a_eq (WKB в ED запрещён, Q'/Q^1.5 ~ 140).
КРИТИЧНО: все солверы с плотной t_eval на сетке (иначе баг выборки, ~2.4% на r).
Якоря: r_pure=0.637484, u(rec)=0.81803, r_mat_init(u=1)=0.69155,
r_floc_init(старый наклон 0.8947)=0.66026, r_norad=0.77898,
E: 1.0/0.708/0.501/0.0096(абс.; 0.0191 - фактор затухания от rec),
P(rec)=0.3749, Q(rec)=1.1247, f_loc(rec)=0.8895=u*(rec).
Старые эталоны (0.6515, 0.7036, s*=0.8264, f_loc=0.8947 как якорь) НЕДЕЙСТВИТЕЛЬНЫ.
"""
import numpy as np
from scipy.integrate import solve_ivp

Omm, Omr = 0.30, 9.1e-5
OmL = 1.0 - Omm - Omr
a_ED, a_rec = 1e-6, 1.0/1100.0


def PQ(a, Omr_=Omr):
    E2 = Omm*a**-3 + Omr_*a**-4 + OmL
    P = 2.0 - (3*Omm*a**-3 + 4*Omr_*a**-4)/(2*E2)
    return P, 1.5*Omm*a**-3/E2


def build(Omr_=Omr, a_start=1e-6, u0=None, n=30003):
    """Полный прогон: от ED до сегодня. Mészáros-init по умолчанию.
    Возвращает словарь траекторий и якорных величин."""
    N = np.linspace(np.log(a_start), 0.0, n)
    with np.errstate(divide="ignore"):
        extra = [x for x in (np.log(Omr_/Omm) if Omr_ > 0 else None, np.log(a_rec))
                 if x is not None and np.log(a_start) < x < 0.0]
    N = np.unique(np.concatenate([N, extra]))
    a = np.exp(N)
    Pv, Qv = PQ(a, Omr_)
    if u0 is None:
        beta0 = a_start/(Omr_/Omm)
        u0 = 1.5*beta0/(1.0 + 1.5*beta0)

    def rhs(N_, y):
        P_, Q_ = PQ(np.exp(N_), Omr_)
        return [Q_ - P_*y[0] - y[0]**2, -P_*y[1]]

    sol = solve_ivp(rhs, (np.log(a_start), 0.0), [u0, 1.0], t_eval=N,
                    method="DOP853", rtol=1e-10, atol=1e-14)
    u, E = sol.y[0], sol.y[1]
    D = np.exp(np.concatenate([[0.0], np.cumsum((u[1:] + u[:-1])/2*np.diff(N))]))

    i_eq = _idx(N, np.log(Omr_/Omm)) if Omr_ > 0 else None
    i_rec = _idx(N, np.log(a_rec))
    r = (D[-1]/a[-1])/(D[i_rec]/a[i_rec])
    return {"N": N, "a": a, "u": u, "E": E, "D": D,
            "P": Pv, "Q": Qv, "r": r, "i_rec": i_rec, "i_eq": i_eq}


def _idx(N, target):
    """Индекс ближайшего узла сетки к лог-значению target (поиск по N)."""
    return int(np.argmin(np.abs(N - target)))


def run_from_rec(u0, Omr_=Omr, n=30003):
    """Init от a_rec вперёд: D(rec)=1, наклон u0.
    r_matter_init = run_from_rec(1.0)  (чистая материя, D ~ a);
    r_floc_init(старый наклон) = run_from_rec(0.8947)."""
    N = np.linspace(np.log(a_rec), 0.0, n)

    def rhs(N_, y):
        P_, Q_ = PQ(np.exp(N_), Omr_)
        return [Q_ - P_*y[0] - y[0]**2, -P_*y[1]]

    sol = solve_ivp(rhs, (np.log(a_rec), 0.0), [u0, 1.0], t_eval=N,
                    method="DOP853", rtol=1e-10, atol=1e-14)
    u, E = sol.y[0], sol.y[1]
    D = np.exp(np.concatenate([[0.0], np.cumsum((u[1:] + u[:-1])/2*np.diff(N))]))
    return {"N": N, "a": np.exp(N), "u": u, "E": E, "D": D,
            "r": (D[-1]/np.exp(N[-1]))/(D[0]/np.exp(N[0]))}


ANCHORS = {
    "r_pure": 0.637484,
    "u_rec": 0.81803,
    "r_mat_init": 0.69155,          # = run_from_rec(1.0), НЕ build(u0=1.0)
    "r_floc_init_old_slope": 0.66026,  # = run_from_rec(0.8947)
    "r_norad": 0.77901,             # build(Omr_=0); init u0=1.0
    "f_loc_rec": 0.8895,            # = u*(rec) = (sqrt(P^2+4Q)-P)/2 на rec
    "P_rec": 0.3749,
    "Q_rec": 1.1247,
    "E_a_eq": 0.708,
    "E_rec": 0.501,
    "E_today_abs": 0.0096,          # 0.0191 - это ФАКТОР exp(-int_P dN) от rec
    "E_factor_rec_to_today": 0.0191,
    "phase_ED_to_eq": 0.3449,
    "phase_eq_to_rec": 0.3462,
    "phase_ED_to_rec": 0.6911,
    "phase_rec_to_today": 3.9596,
}


def validate(verbose=True):
    """Полная якорная батарея. Возвращает список (имя, значение, эталон, откл)."""
    out = []
    m = build()
    mr = run_from_rec(1.0)
    mf = run_from_rec(0.8947)
    mn = build(Omr_=0.0, u0=1.0)
    a_eq, a0 = Omr/Omm, 1.0
    P_rec, Q_rec = PQ(a_rec)
    u_star_rec = (np.sqrt(P_rec**2 + 4*Q_rec) - P_rec)/2.0
    phase_rec_today = np.trapezoid(m["P"][m["i_rec"]:], m["N"][m["i_rec"]:])

    checks = [
        ("r_pure", m["r"], ANCHORS["r_pure"]),
        ("u_rec", m["u"][m["i_rec"]], ANCHORS["u_rec"]),
        ("r_mat_init", mr["r"], ANCHORS["r_mat_init"]),
        ("r_floc_init_old_slope", mf["r"], ANCHORS["r_floc_init_old_slope"]),
        ("r_norad", mn["r"], ANCHORS["r_norad"]),
        ("f_loc_rec=u*(rec)", u_star_rec, ANCHORS["f_loc_rec"]),
        ("P_rec", P_rec, ANCHORS["P_rec"]),
        ("Q_rec", Q_rec, ANCHORS["Q_rec"]),
        ("E_a_eq", m["E"][m["i_eq"]], ANCHORS["E_a_eq"]),
        ("E_rec", m["E"][m["i_rec"]], ANCHORS["E_rec"]),
        ("E_today_abs", m["E"][-1], ANCHORS["E_today_abs"]),
        ("E_factor_rec_to_today",
         m["E"][-1]/m["E"][m["i_rec"]], ANCHORS["E_factor_rec_to_today"]),
        ("phase_ED_to_eq",
         np.trapezoid(m["P"][:m["i_eq"]+1], m["N"][:m["i_eq"]+1]),
         ANCHORS["phase_ED_to_eq"]),
        ("phase_rec_to_today", phase_rec_today, ANCHORS["phase_rec_to_today"]),
    ]
    for name, val, ref in checks:
        dev = abs(val - ref)/abs(ref) if ref != 0 else abs(val)
        out.append((name, val, ref, dev))
        if verbose:
            print(f"{name:26s} {val:12.6f}  ref {ref:12.6f}  dev {dev:.1e}")
    return out


if __name__ == "__main__":
    validate()
