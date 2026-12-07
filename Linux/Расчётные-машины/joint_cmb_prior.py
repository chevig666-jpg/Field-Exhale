"""Протокол §4.6: Планк как гауссов приор ω_c(rec) = 0.1200 ± 0.0011.

Отличие от §2.13/joint_cmb.py. Там Планк входил ЖЁСТКИМ равенством
ω_c(rec) = 0.1200, то есть с нулевой ошибкой. Здесь — гауссов приор, один
член в χ²:

    χ²_total = χ²_BAO(A) + ((ω_c(0)·(1+ε) − 0.1200)/0.0011)²

Для ΛCDM ε = 0. Параметры — (Ωm, A), а h = c/(100·A·r_d) ВЫВОДИТСЯ: при
жёстком равенстве A профилировалось, а h привязывалось к нему уравнением;
в приоре корня нет, и свободное h рядом со свободным A было бы двойным
счётом одной нормировки.

Конвенция: z_rec = 1100 (a_rec = 1/1100), как в machine.py.

Стратегия счёта. Минимум ищется локально вокруг жёсткого решения из
`run/joint_cmb.json`: 9 точек стенсила → квадратичная модель → минимум и
гессиан (1σ) → 2–3 полирующих шага. Это ~12 вычислений узла на точку вместо
60–100 у Нелдера–Мида.

    python joint_cmb_prior.py lcdm
    python joint_cmb_prior.py 0.9 0.06
    python joint_cmb_prior.py 0.9 0.03,0.045,0.06,0.075,0.09
"""
from __future__ import annotations

import json
import math
import os
import sys

import numpy as np
from scipy.optimize import minimize

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

C_KMS = 299792.458
RD = 147.09
WB = 0.02237
WC = 0.1200
SIG_WC = 0.0011
A_REC = 1.0 / 1100.0
OR_H2 = 2.469e-5
OUT = "/tmp/opencode/run/joint_prior.json"


def write_json_atomic(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w") as f:
        json.dump(payload, f, indent=1, default=float)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path) as f:
        saved = json.load(f)
    if (saved["status"] != payload["status"]
            or saved["completed_points"] != payload["completed_points"]):
        raise IOError(f"JSON checkpoint verification failed: {path}")


# ------------------------------------------------------------------ χ² BAO
def chi2_bao(r, A, z, val, qty, cov):
    """χ² при ФИКСИРОВАННОЙ амплитуде A (не профилированной)."""
    sol, m = r["_sol"], r["m"]

    def Efun(zz):
        a = 1.0 / (1.0 + zz)
        u, x, rc = S.state_at(sol, a)
        return math.sqrt(S._derived(u, x, rc, a, m)[0])

    dm, dh = P.distances(Efun)
    out = []
    for zi, q in zip(z, qty):
        Zi = float(zi)
        dmv, dhv = float(dm(Zi)), float(dh(Zi))
        if q == "DM_over_rs":
            out.append(A * dmv)
        elif q == "DH_over_rs":
            out.append(A * dhv)
        else:
            out.append((Zi * (A * dmv) ** 2 * (A * dhv)) ** (1 / 3))
    d = np.array(out) - val
    return float(d @ np.linalg.solve(cov, d))


def chi2_lcdm_prior(om, A, z, val, qty, cov):
    """ΛCDM: приора нет по ε, но ω_c(0) = Ωc h² должен равняться 0.1200."""
    h = C_KMS / (A * RD) / 100.0
    ob = WB / (h * h)
    oc = om - ob
    if oc <= 1e-4 or ob <= 1e-4:
        return dict(chi2=1e9)
    Efun = lambda zz: np.sqrt(om * (1 + np.asarray(zz, float)) ** 3 + OR_H2
                              + (1 - om - OR_H2))
    dm, dh = P.distances(Efun)
    out = []
    for zi, q in zip(z, qty):
        Zi = float(zi)
        dmv, dhv = float(dm(Zi)), float(dh(Zi))
        if q == "DM_over_rs":
            out.append(A * dmv)
        elif q == "DH_over_rs":
            out.append(A * dhv)
        else:
            out.append((Zi * (A * dmv) ** 2 * (A * dhv)) ** (1 / 3))
    d = np.array(out) - val
    c2 = float(d @ np.linalg.solve(cov, d))
    wc0 = oc * h * h
    pr = ((wc0 - WC) / SIG_WC) ** 2
    return dict(om=om, A=A, h=h, ob=ob, oc=oc, wc0=wc0,
                chi2_bao=c2, prior=pr, chi2=c2 + pr, eps=0.0, dc=0.0)


def family_point(om, A, m, dc, br, z, val, qty, cov):
    h = C_KMS / (A * RD) / 100.0
    ob = WB / (h * h)
    oc = om - ob
    if oc <= 1e-4 or ob <= 1e-4:
        raise ValueError("плохие плотности")
    S.OPHI0 = 1.0 - om - S.OR0
    S.OB0 = ob
    r = S.node(m, dc, br)
    c2 = chi2_bao(r, A, z, val, qty, cov)
    u_rec = S.state_at(r["_sol"], A_REC)[0]
    u_0 = S.state_at(r["_sol"], 1.0)[0]
    du = u_rec - u_0
    eps = math.exp(dc * du) - 1.0
    wc0 = oc * h * h
    pr = ((wc0 * (1.0 + eps) - WC) / SIG_WC) ** 2
    return dict(om=om, A=A, h=h, ob=ob, oc=oc, wc0=wc0, wc_rec=wc0 * (1 + eps),
                eps=eps, du=du, chi2_bao=c2, prior=pr, chi2=c2 + pr,
                m=m, dc=dc, branch=br, om_m=om, weff0=r["weff0"])


# ------------------------------------------------------- локальный поиск
def fit_quad(pts):
    """Квадратичная модель по 9 точкам в МАСШТАБИРОВАННЫХ координатах.

    pts: (i, j, f), где i,j ∈ {-1,0,1} — смещения в единицах шага s.
    Возвращает (g, H) в координатах u = (x − x0)/s:
        f ≈ c0 + g·u + ½ uᵀH u.

    Масштабирование обязательно: Ωm ~ 0,3, A ~ 30, и без него lstsq вырожден
    (A² ~ 900 против Ωm² ~ 0,09), коэффициенты — мусор. Именно на этом первый
    вариант «ушёл» с вершины: 11,78 вместо 8,70 при Ωm = 0,2922.
    """
    X = np.array([[1.0, i, j, i * i, i * j, j * j] for i, j, _ in pts])
    y = np.array([v for _, _, v in pts])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    c0, g1, g2, h11, h12, h22 = coef
    H = np.array([[2 * h11, h12], [h12, 2 * h22]])
    g = np.array([g1, g2])
    return g, H


def _safe_chi2(f, om, A):
    try:
        d = f(om, A)
        v = float(d["chi2"])
        return v if np.isfinite(v) and v < 1e8 else 1e9
    except Exception:
        return 1e9


def minimise(center, f, steps=(0.004, 0.08), iters=2, max_step=(0.008, 0.12)):
    """Локальный минимум: стенсил 3×3 → квадратика → Ньютон с backtracking.

    Стенсил даёт кривизну H, градиент уточняется конечными разностями, шаг
    принимается только если χ² уменьшился. Никаких шагов вслепую: первая
    версия принимала шаг по мусорному H и уходила на 0,008 по Ωm.
    """
    x0 = np.array(center, float)
    s = np.array(steps, float)
    pts, best = [], (x0.copy(), 1e9)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            x = x0 + np.array([i, j]) * s
            v = _safe_chi2(f, x[0], x[1])
            pts.append((i, j, v))
            if v < best[1]:
                best = (x.copy(), v)
    g, H = fit_quad(pts)
    x, fbest = best

    # шаг 1: минимум квадратичной модели
    try:
        u = -np.linalg.solve(H, g)
        dx = s * u
        dx = np.array([np.clip(dx[0], -max_step[0], max_step[0]),
                       np.clip(dx[1], -max_step[1], max_step[1])])
        xn = x + dx
        vn = _safe_chi2(f, xn[0], xn[1])
        if vn < fbest - 1e-6:
            x, fbest = xn, vn
    except np.linalg.LinAlgError:
        pass

    # шаги 2..: Ньютон по конечно-разностному градиенту, H — из стенсила
    for _ in range(iters):
        h1, h2 = s[0] * 0.5, s[1] * 0.5
        f0 = _safe_chi2(f, x[0], x[1])
        gx = np.array([(_safe_chi2(f, x[0] + h1, x[1]) - f0) / h1,
                       (_safe_chi2(f, x[0], x[1] + h2) - f0) / h2]) * s
        try:
            dx = -s * np.linalg.solve(H, gx)
        except np.linalg.LinAlgError:
            break
        dx = np.array([np.clip(dx[0], -max_step[0], max_step[0]),
                       np.clip(dx[1], -max_step[1], max_step[1])])
        ok = False
        for _k in range(4):
            xn = x + dx
            vn = _safe_chi2(f, xn[0], xn[1])
            if vn < fbest - 1e-6:
                x, fbest = xn, vn
                ok = True
                break
            dx = dx * 0.5
        if not ok:
            break
    return f(x[0], x[1]), H


def hard_center(m, dc):
    """(Ωm, A) из жёсткого решения §2.13 (run/joint_cmb.json)."""
    try:
        with open("/tmp/opencode/run/joint_cmb.json") as f:
            data = json.load(f)
    except FileNotFoundError:
        return None, None
    if not isinstance(data, dict) or data.get("status") != "complete":
        return None, None
    config = data.get("configuration", {})
    if not math.isclose(config.get("a_rec", float("nan")), A_REC):
        return None, None
    rows = data.get("rows", [])
    expected = data.get("expected_points")
    if (not isinstance(rows, list) or not isinstance(expected, int)
            or data.get("completed_points") != expected or len(rows) != expected
            or data.get("errors") or any(not r.get("converged", False) for r in rows)):
        return None, None
    for r in rows:
        if abs(r["m"] - m) < 1e-6 and abs(r["dc"] - dc) < 1e-6:
            A = C_KMS / (RD * 100.0 * r["h"])
            return (r["om_m"], A), r
    return None, None


def main():
    z, val, qty, cov = P.load_desi()
    args = sys.argv[1:]
    if not args:
        print("использование: joint_cmb_prior.py lcdm | <m> <dc[,dc...]>")
        return

    rows = []
    is_lcdm = args[0] == "lcdm"
    m = None if is_lcdm else float(args[0])
    dcs = [] if is_lcdm else (
        [float(x) for x in args[1].split(",")] if len(args) > 1 else [0.06]
    )
    configuration = {
        "mode": "lcdm" if is_lcdm else "family",
        "m": m,
        "dcs": dcs,
        "branch": "B",
        "a_rec": A_REC,
        "sigma_omega_c": SIG_WC,
    }
    expected_points = 1 if is_lcdm else len(dcs)

    def save_snapshot(status, errors=None):
        payload = {
            "status": status,
            "completed_points": len(rows),
            "expected_points": expected_points,
            "configuration": configuration,
            "errors": errors or [],
            "rows": sorted(rows, key=lambda r: (r.get("m", 0.0), r.get("dc", 0.0))),
        }
        write_json_atomic(OUT, payload)

    save_snapshot("running")
    if is_lcdm:
        print("=" * 78)
        print("ΛCDM + приор Планка (σ(ω_c) = 0.0011)")
        print("=" * 78)
        # §4.6, контроль: семейная строка m = 0,9, dc = 0 — это не ΛCDM.
        # Старт из канонического центра ΛCDM-приора (h = 0,6890, harness.py);
        # иначе локальный оптимизатор остаётся на семейной строке и даёт
        # chi2_BAO ~ 54 вместо ~10,3.
        A0 = C_KMS / (RD * 100.0 * 0.6890)
        try:
            d, H = minimise((0.2999, A0),
                            lambda om, A: chi2_lcdm_prior(om, A, z, val, qty, cov))
            required = ("om", "A", "h", "wc0", "chi2_bao", "prior", "chi2")
            if (not all(math.isfinite(float(d[key])) for key in required)
                    or d["chi2"] >= 1e8):
                raise RuntimeError("optimizer did not find a finite LCDM fit")
        except Exception as e:
            save_snapshot("error", [f"{type(e).__name__}: {e}"])
            raise
        print(f"  Ωm = {d['om']:.4f}  A = {d['A']:.4f}  h = {d['h']:.4f}  "
              f"ω_c(0) = {d['wc0']:.5f}  приор = {d['prior']:.4f}")
        print(f"  χ²_BAO = {d['chi2_bao']:.4f}   χ²_total = {d['chi2']:.4f}")
        rows.append(d)
        save_snapshot("partial")
    else:
        print("=" * 78)
        print(f"Семья m = {m}, приор Планка; вариант А (с переносом)")
        print("=" * 78)
        print(f"  {'dc':>5} {'Ωm':>7} {'h':>7} {'ε':>8} {'ω_c(0)':>8} "
              f"{'χ²_BAO':>8} {'приор':>8} {'χ²':>8}")
        for index, dc in enumerate(dcs):
            try:
                c, hard = hard_center(m, dc)
            except Exception as e:
                error = f"cannot read hard profile: {type(e).__name__}: {e}"
                save_snapshot("error", [error])
                raise
            if c is None:
                error = f"dc={dc}: нет жёсткого решения в joint_cmb.json"
                save_snapshot("error", [error])
                raise ValueError(error)
            try:
                d, H = minimise(c, lambda om, A: family_point(om, A, m, dc, "B",
                                                              z, val, qty, cov))
                required = ("om", "A", "h", "wc0", "chi2_bao", "prior", "chi2")
                if (not all(math.isfinite(float(d[key])) for key in required)
                        or d["chi2"] >= 1e8):
                    raise RuntimeError("optimizer did not find a finite family fit")
            except Exception as e:
                error = f"m={m:g}, dc={dc:g}: {type(e).__name__}: {e}"
                save_snapshot("error", [error])
                raise
            d["hard"] = dict(om_m=hard["om_m"], h=hard["h"], chi2=hard["chi2"],
                             eps=hard["eps"])
            rows.append(d)
            if index == 0:
                save_snapshot("partial")
            print(f"  {dc:>5.3f} {d['om']:>7.4f} {d['h']:>7.4f} "
                  f"{100*d['eps']:>+7.2f}% {d['wc0']:>8.5f} "
                  f"{d['chi2_bao']:>8.3f} {d['prior']:>8.2f} {d['chi2']:>8.3f}",
                  flush=True)

    if len(rows) != expected_points:
        error = "result count does not match expected point count"
        save_snapshot("error", [error])
        raise RuntimeError(error)
    save_snapshot("complete")
    print(f"\nсохранено: {OUT} ({len(rows)} строк, status=complete)")


if __name__ == "__main__":
    main()
