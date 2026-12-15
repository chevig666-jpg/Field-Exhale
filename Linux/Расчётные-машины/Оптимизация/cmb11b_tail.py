"""High-k хвост линзионного потенциала: только PH, сетка 0,3…2,5.

Зачем отдельный драйвер. Полная сетка 2267 точек кончается на k = 0,3; этого
хватает для нелинзенного C_l при l ≤ 2708, но не для C_L^φφ: при L = 2500 на
k > 0,3 приходится ~79% интеграла (канон 2.11). Хвост считается отдельно,
потому что: (а) TH/EH для него не нужны, (б) иерархия должна быть длиннее —
при k = 2,5 нужно l ≳ k·η_rec ≈ 700, а производственный LMAX = 120, (в) на
больших k нужна более частая χ-сетка проекции.

Решатель тот же Radau, но с разреженным якобианом: матрица имеет вид
«10 плотных столбцов (низшие моменты, через метрику) + тридиагональные блоки
J, G, E», поэтому splu дешевле плотного LU. Физика не меняется — только
линейная алгебра; это проверяется сравнением с производственным PH на
k = 0,3 (тест T1 в предрегистрации хвоста).

    python3 cmb11b_tail.py --grid-file grid_step1_planck_tail_k03_k26_dln003.npy \
        --tag stage1_planck_weyl_tail_20261214 --bg-tag stage1_planck \
        --lmax 2708 --hierarchy-lmax 1024 --n-uniform 80000 \
        --ztc 20000 --a-start 1e-6 --workers 4 --index-step 16
"""
from __future__ import annotations

import argparse
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from datetime import datetime
import os
import time
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.sparse import csc_matrix
from scipy.special import spherical_jn

import cmb11b as M
from diag_total import bf_bg
from cmb11b_cl import atomic_save, append_run_log, sha256_file

PHONE_DATA = Path(M.RUN)
PHONE_LOGS = PHONE_DATA.parent / "Чекпоинт"

_W = {}


def jac_pattern(lmax, extra=0):
    """Разреженность rhs_full: плотные столбцы метрики + тридиагонали.

    Состояние: [Dg,qg,Pg, J(3..lmax), Dc,vc,Db,vb, Dr,qr,Pr, G(3..lmax),
    E(2..lmax)] и, у семейного фона (extra=2), [chi,chip] в конце.
    Phi, Psi, Phi_p зависят ровно от Dg,qg,Dc,vc,Db,vb,Dr,qr,Pg,Pr, а у
    семьи ещё от chi,chip — это 10+extra столбцов, плотных по всем строкам.
    Последние extra строк (dchi, dchip) плотны по всем столбцам: dchip
    зависит от E[0] через Psi_p (Pi_p -> dPg -> polter), а dchi = chip.
    J/G/E связаны только с соседями по l.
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


def solve_k_sparse(k, b, N, stats=None, jac=True):
    """M.solve_k с разреженным якобианом Radau (та же физика и допуски)."""
    N = np.asarray(N, dtype=float)
    N0 = np.log(M.A_START)
    Ntc = np.log(M.A_TC)
    fam = getattr(b, "family", False)
    init_tc = M.initial_tc_fam if fam else M.initial_tc
    rhs_tc = M.rhs_tc_fam if fam else M.rhs_tc
    to_full = M.state_full_from_tc_fam if fam else M.state_full_from_tc
    rhs_full = M.rhs_full_fam if fam else M.rhs_full
    y0 = init_tc(k, b)
    t0 = time.time()
    eval_tc = np.unique(np.concatenate(
        ([N0], N[(N > N0) & (N < Ntc)], [Ntc])))
    s1 = solve_ivp(rhs_tc, (N0, Ntc), y0, method="DOP853",
                   rtol=1e-10, atol=1e-14, t_eval=eval_tc, args=(k, b))
    if not s1.success:
        raise RuntimeError("tc: " + s1.message)
    y1 = to_full(s1.y[:, -1], k, b)
    eval_full = np.unique(np.concatenate(
        ([Ntc], N[(N > Ntc) & (N < 0.0)], [0.0])))
    kw = {}
    if jac:
        kw["jac_sparsity"] = jac_pattern(M.LMAX, 2 if fam else 0)
    s2 = solve_ivp(rhs_full, (Ntc, 0.0), y1, method="Radau",
                   rtol=1e-8, atol=1e-12, t_eval=eval_full, args=(k, b),
                   **kw)
    if not s2.success:
        raise RuntimeError("full: " + s2.message)
    Nsol = np.concatenate([s1.t, s2.t[1:]])
    Ytc = np.column_stack([
        to_full(s1.y[:, i], k, b) for i in range(s1.y.shape[1])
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
    if stats is not None:
        stats["seconds"] = time.time() - t0
    return Y


def bessel_transform_fast(x, f, lmax):
    """out[l] = sum_x j_l(x) f(x), l=0..lmax; x равномерна и > 0.

    Восходящая рекуррентность j_{l+1} = (2l+1)/x j_l - j_{l-1} устойчива
    при x > l; около и ниже точки поворота (|x-l| <~ 10 l^(1/3)) значение
    берётся из scipy.special.spherical_jn, ниже — ноль (там j_l < 1e-13
    от амплитуды).  Точность против прямого spherical_jn: ≤ 6e-11
    (lmax=2708, n_uniform=2000, отчёт 14.12.2026).
    """
    x = np.asarray(x, dtype=float)
    f = np.asarray(f, dtype=float)
    out = np.zeros(lmax + 1)
    xin = np.where(x > 0, x, 1.0)
    jm = np.where(x > 0, np.sin(x) / xin, 1.0)
    jt = np.where(x > 0, np.sin(x) / xin**2 - np.cos(x) / xin, 0.0)
    out[0] = jm @ f
    if lmax >= 1:
        out[1] = jt @ f
    for l in range(1, lmax):
        jn = ((2 * l + 1) / xin) * jt - jm
        lim_hi = l + 1 + 10.0 * (l + 1) ** (1.0 / 3.0)
        m = x < lim_hi
        if np.any(m):
            lim_lo = l + 1 - 10.0 * (l + 1) ** (1.0 / 3.0)
            jn[m] = 0.0
            win = m & (x >= lim_lo)
            if np.any(win):
                jn[win] = spherical_jn(l + 1, x[win])
        out[l + 1] = jn @ f
        jm, jt = jt, jn
    return out


def weyl_from_profile_fast(chi, phi_w, ls, k, chi_rec, n_uniform=10000,
                           n_log=400, chi_split=None):
    """Та же проекция, что M.weyl_from_profile, но через bessel_transform_fast."""
    chi_s = np.asarray(chi, dtype=float)
    phi_s = np.asarray(phi_w, dtype=float)
    order = np.argsort(chi_s)
    chi_s = chi_s[order]
    phi_s = phi_s[order]
    chi_lo = float(chi_s[0])
    n_hi = n_uniform - n_log + 1
    if n_hi < 8:
        raise RuntimeError("weyl: n_uniform too small")
    dln = np.log(1000.0) / (n_log - 1.0)
    if chi_split is None:
        chi_split = chi_rec / (dln * (n_hi - 1) + 1.0)
        chi_split = min(chi_split, 0.5 * chi_rec)
        chi_split = max(chi_split, chi_lo * 1.001)
    keep = (chi_s >= chi_lo) & (chi_s <= chi_rec)
    if keep.sum() < 4:
        raise RuntimeError("weyl: too few source nodes inside chi_rec")
    sp = CubicSpline(chi_s[keep], phi_s[keep])
    cu = np.concatenate([
        np.geomspace(chi_split * 1e-3, chi_split, n_log),
        np.linspace(chi_split, chi_rec, n_hi)[1:]])
    pw = sp(np.clip(cu, chi_lo, chi_rec))
    src = -2.0 * (chi_rec - cu) / (chi_rec * cu) * pw
    w = np.zeros_like(cu)
    w[1:-1] = 0.5 * (cu[2:] - cu[:-2])
    w[0] = 0.5 * (cu[1] - cu[0])
    w[-1] = 0.5 * (cu[-1] - cu[-2])
    f = src * w
    x = k * cu
    ls = np.asarray(ls, dtype=float)
    all_j = bessel_transform_fast(x, f, int(np.max(ls)))
    return all_j[ls.astype(int)]


def weyl_l_uniform_fast(s, lmax, k, n_uniform=10000, n_log=400,
                        chi_split=None):
    eta = np.asarray(s["eta"], dtype=float)
    g = np.asarray(s["g"], dtype=float)
    chi = s["eta0"] - eta
    chi_rec = float(chi[int(np.argmax(g))])
    phi_w = 0.5 * (np.asarray(s["Phi"], dtype=float)
                   + np.asarray(s["Psi"], dtype=float))
    return weyl_from_profile_fast(chi, phi_w, np.arange(2, lmax + 1), k,
                                  chi_rec, n_uniform=n_uniform, n_log=n_log,
                                  chi_split=chi_split)


def eta_rec_mpc(b):
    """Конформный возраст рекомбинации η(z=1091), Мпк: eta_rec / h0.

    Именно возраст от Большого взрыва (≈ 280 Мпк), а не расстояние до
    последнего рассеяния (η0 − η_rec ≈ 13833 Мпк): иерархия моментов на
    отцеплении идёт до l ~ k·η_rec(возраст).  b.eta — конформный возраст
    в единицах 1/H0, h0 = H0/c в Мпк^-1.
    """
    eta_rec = float(b.eta(np.log(1.0 / 1091.0)))
    return eta_rec / M.h0()


def initialize_worker(bg_tag, n_uniform, hierarchy_lmax, factor, a_tc,
                      a_start, physical_bg, jac):
    M.A_TC = float(a_tc)
    M.A_START = float(a_start)
    path = Path(M.RUN) / f"cmb_bg_{bg_tag}.npz"
    b = M.Bg(str(path)) if physical_bg else bf_bg(str(path))
    M.set_h0(M.bg_h(b))
    _W["bg"] = b
    _W["N"] = M.make_grid()
    _W["n_uniform"] = int(n_uniform)
    _W["jac"] = bool(jac)
    _W["hierarchy_lmax"] = int(hierarchy_lmax)
    _W["factor"] = float(factor)
    _W["eta_rec"] = eta_rec_mpc(b)
    _W["pattern"] = {}


def lmax_for(k_mpc):
    fixed = _W["hierarchy_lmax"]
    if fixed > 0:
        return fixed
    need = int(np.ceil(_W["factor"] * k_mpc * _W["eta_rec"]))
    return max(120, need)


def compute_one(item):
    i, k_mpc, lmax = item
    start = time.monotonic()
    M.LMAX = lmax_for(k_mpc)
    k = k_mpc / M.h0()
    stats = {}
    states = solve_k_sparse(k, _W["bg"], _W["N"], stats=stats, jac=_W["jac"])
    source = M.source_grid(k, states, _W["bg"], _W["N"])
    phi = weyl_l_uniform_fast(source, lmax, k, n_uniform=_W["n_uniform"])
    return (i, phi, int(stats["nfev_tc"]), int(stats["nfev_full"]),
            M.LMAX, time.monotonic() - start)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid-file", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--bg-tag", default="stage1_planck")
    ap.add_argument("--lmax", type=int, default=2708)
    ap.add_argument("--hierarchy-lmax", type=int, default=0,
                    help="фиксированный LMAX иерархии; 0 — авто по k")
    ap.add_argument("--hierarchy-factor", type=float, default=1.3,
                    help="LMAX = max(120, ceil(factor·k·eta_rec)) при авто")
    ap.add_argument("--n-uniform", type=int, default=80000)
    ap.add_argument("--ztc", type=float, default=20000.0)
    ap.add_argument("--a-start", type=float, default=1e-6)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--solver", default="Radau+sparse")
    ap.add_argument("--jac-sparse", action="store_true", default=True)
    ap.add_argument("--no-jac-sparse", dest="jac_sparse",
                    action="store_false")
    ap.add_argument("--physical-bg", action="store_true")
    ap.add_argument("--index-start", type=int, default=0)
    ap.add_argument("--index-stop", type=int, default=None)
    ap.add_argument("--index-step", type=int, default=1)
    ap.add_argument("--checkpoint-every", type=int, default=1)
    ap.add_argument("--stall-timeout", type=float, default=10800.0)
    ap.add_argument("--no-sync", action="store_true")
    args = ap.parse_args()

    grid_path = Path(args.grid_file)
    ks = np.asarray(np.load(grid_path), dtype=float)
    nk = len(ks)
    stop = nk if args.index_stop is None else args.index_stop
    indices = np.arange(args.index_start, stop, args.index_step)

    bg_path = Path(PHONE_DATA) / f"cmb_bg_{args.bg_tag}.npz"
    grid_sha = sha256_file(grid_path)
    bg_sha = sha256_file(bg_path)
    a_tc = 1.0 / (args.ztc + 1.0)
    checkpoint = Path(PHONE_DATA) / f"cmb11b_checkpoint_{args.tag}.npz"
    report = Path(PHONE_LOGS) / f"cmb11b_run_{args.tag}_{datetime.now():%Y%m%dT%H%M%S}.md"

    lmax = args.lmax
    PH = np.zeros((nk, lmax - 1))
    TH = np.zeros_like(PH)
    EH = np.zeros_like(PH)
    done = np.zeros(nk, dtype=bool)
    nfev_tc = np.zeros(nk, dtype=np.int32)
    nfev_full = np.zeros(nk, dtype=np.int32)
    hierarchy_used = np.zeros(nk, dtype=np.int32)

    def meta():
        return dict(
            ks=ks, lmax=lmax, tag=args.tag, solver=args.solver,
            n_uniform=args.n_uniform, a_tc=a_tc, a_start=args.a_start,
            hierarchy_lmax=np.array(args.hierarchy_lmax),
            hierarchy_factor=np.array(args.hierarchy_factor),
            jac_sparse=np.array(args.jac_sparse),
            projection=np.array("bessel_recurrence+scipy_window"),
            bg_sha256=np.array(bg_sha), grid_sha256=np.array(grid_sha))

    def save():
        atomic_save(checkpoint, TH=TH, EH=EH, PH=PH, done=done,
                    nfev_tc=nfev_tc, nfev_full=nfev_full,
                    hierarchy_used=hierarchy_used, **meta())

    if checkpoint.exists():
        with np.load(checkpoint) as saved:
            same = (np.array_equal(saved["ks"], ks)
                    and int(saved["lmax"]) == lmax
                    and str(saved["tag"].item()) == args.tag
                    and int(saved["n_uniform"]) == args.n_uniform
                    and float(saved["a_tc"]) == a_tc
                    and int(saved["hierarchy_lmax"]) == args.hierarchy_lmax
                    and float(saved["hierarchy_factor"])
                    == args.hierarchy_factor
                    and str(saved["projection"].item())
                    == "bessel_recurrence+scipy_window"
                    and str(saved["bg_sha256"].item()) == bg_sha
                    and str(saved["grid_sha256"].item()) == grid_sha)
            if not same:
                raise SystemExit(
                    f"{checkpoint}: метаданные не совпадают с этим прогоном; "
                    "выберите новый --tag")
            PH[:] = saved["PH"]
            done[:] = saved["done"].astype(bool)
            nfev_tc[:] = saved["nfev_tc"]
            nfev_full[:] = saved["nfev_full"]
            hierarchy_used[:] = saved["hierarchy_used"]

    pending_indices = [int(i) for i in indices if not done[i]]
    append_run_log(
        report,
        f"Хвост: tag={args.tag}, grid={grid_path.name} "
        f"({grid_sha[:12]}…), bg={args.bg_tag} ({bg_sha[:12]}…), "
        f"точек {len(indices)}, готово {int(done[indices].sum())}, "
        f"ожидают {pending_indices}; hierarchy_lmax={args.hierarchy_lmax}, "
        f"n_uniform={args.n_uniform}, hierarchy_lmax={args.hierarchy_lmax}, "
        f"factor={args.hierarchy_factor}, jac_sparse={args.jac_sparse}.",
        sync=not args.no_sync)

    pending = [(i, float(ks[i]), lmax) for i in pending_indices]
    last_heartbeat = time.monotonic()
    last_done = time.monotonic()
    completed = 0
    while pending:
        with ProcessPoolExecutor(
                max_workers=args.workers,
                initializer=initialize_worker,
                initargs=(args.bg_tag, args.n_uniform, args.hierarchy_lmax,
                          args.hierarchy_factor, a_tc, args.a_start,
                          args.physical_bg, args.jac_sparse)) as pool:
            futures = {pool.submit(compute_one, item): item
                       for item in pending}
            unfinished = set(futures)
            while unfinished:
                done_set, unfinished = wait(
                    unfinished, timeout=60, return_when=FIRST_COMPLETED)
                if not done_set:
                    now = time.monotonic()
                    if (args.stall_timeout > 0
                            and now - last_done >= args.stall_timeout):
                        exc = TimeoutError(
                            f"нет завершённых точек {now-last_done:.0f} с; "
                            f"ожидают индексы="
                            f"{[futures[f][0] for f in unfinished]}")
                        append_run_log(report, "Сторож: " + str(exc),
                                       exc=exc, sync=not args.no_sync)
                        raise exc
                    if now - last_heartbeat >= 300:
                        append_run_log(
                            report,
                            f"Хвост продолжается; прошло "
                            f"{now-last_heartbeat:.0f} с с прошлого пульса; "
                            f"ожидают индексы="
                            f"{[futures[f][0] for f in unfinished]}.",
                            sync=not args.no_sync)
                        last_heartbeat = now
                    continue
                for future in done_set:
                    (i, phi, n_tc, n_full, lm, elapsed) = future.result()
                    PH[i] = phi
                    nfev_tc[i] = n_tc
                    nfev_full[i] = n_full
                    hierarchy_used[i] = lm
                    done[i] = True
                    completed += 1
                    pending = [item for item in pending if item[0] != i]
                    last_done = time.monotonic()
                    print(f"  [{completed}] k={ks[i]:.5f} Mpc^-1: "
                          f"LMAX={lm}, tc {n_tc} f, full {n_full} f, "
                          f"{elapsed:.1f} s", flush=True)
                    if completed % max(1, args.checkpoint_every) == 0:
                        save()
                save()
            save()

    save()
    append_run_log(
        report,
        f"Хвост завершён: {int(done.sum())}/{nk} точек; "
        f"файл {checkpoint}.",
        sync=not args.no_sync)
    print(f"saved: {checkpoint}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
