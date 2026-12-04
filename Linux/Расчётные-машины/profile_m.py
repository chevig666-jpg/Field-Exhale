"""Профиль chi2 по массе поля при dc = 0 на ОФИЦИАЛЬНОЙ ковариации DESI DR2.

Пайплайн:
    solver.node(m, 0, 'B')  ->  E(a)  ->  D_M, D_H, D_V  ->  chi2

Масштаб rd не фиксируется: по каждому m подбирается одна константа
A = c/(H0 rd) (эквивалент rd). Так у семьи 2 параметра (m, A) -- столько же,
сколько у LCDM (Om, A), и сравнение по chi2 честное.

Самопроверка: тот же код на LCDM обязан дать chi2 = 10.27, Om = 0.2975.
Если не даёт -- ошибка в пайплайне, и числам по семье верить нельзя.
"""
import json
import math
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import solver as S

C_KMS = 299792.458
MEAN = os.path.join(DIR, "desi_dr2", "desi_gaussian_bao_ALL_GCcomb_mean.txt")
COV = os.path.join(DIR, "desi_dr2", "desi_gaussian_bao_ALL_GCcomb_cov.txt")


def load_desi():
    z, val, qty = [], [], []
    for line in open(MEAN):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a, b, c = line.split()
        z.append(float(a)); val.append(float(b)); qty.append(c)
    return np.array(z), np.array(val), qty, np.loadtxt(COV)


def distances(Efun, zmax=3.0, n=800):
    """D_M/rd и D_H/rd с единичной амплитудой (A=1). Efun(z) -> H(z)/H0."""
    zs = np.linspace(0.0, zmax, n)
    inv = 1.0 / np.array([Efun(z) for z in zs])
    spl = CubicSpline(zs, inv)
    anti = spl.antiderivative()
    def dm(z):
        return anti(z) - anti(0.0)
    def dh(z):
        return float(spl(z))
    return dm, dh


def chi2_family(r, z, val, qty, cov, with_A=True):
    """chi2 по 13 компонентам; A=c/(H0 rd) подбирается, если with_A."""
    sol = r["_sol"]; m = r["m"]

    def Efun(z):
        a = 1.0 / (1.0 + z)
        u, x, rc = S.state_at(sol, a)
        return math.sqrt(S._derived(u, x, rc, a, m)[0])

    dm, dh = distances(Efun)

    def vec(A):
        out = []
        for zi, q in zip(z, qty):
            if q == "DM_over_rs":
                out.append(A * dm(zi))
            elif q == "DH_over_rs":
                out.append(A * dh(zi))
            else:
                out.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1.0 / 3.0))
        return np.array(out)

    def chi2(A):
        d = vec(A) - val
        return float(d @ np.linalg.solve(cov, d))

    if not with_A:
        return chi2(30.0), 30.0
    # bounded, а не brent: на тяжёлых узлах chi2(A) монотонен, и bracket падает
    res = minimize_scalar(chi2, bounds=(20.0, 45.0), method="bounded",
                          options=dict(xatol=1e-10))
    return float(res.fun), float(res.x)


def chi2_lcdm(om, z, val, qty, cov):
    OR = 2.469e-5
    Efun = lambda zz: math.sqrt(om * (1 + zz) ** 3 + OR + (1 - om - OR))
    dm, dh = distances(Efun)

    def vec(A):
        out = []
        for zi, q in zip(z, qty):
            if q == "DM_over_rs":
                out.append(A * dm(zi))
            elif q == "DH_over_rs":
                out.append(A * dh(zi))
            else:
                out.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1.0 / 3.0))
        return np.array(out)

    def chi2_of_A(A):
        d = vec(A) - val
        return float(d @ np.linalg.solve(cov, d))

    def profile(om_):
        # вложенная 1D-минимизация: сначала A при данном Om
        def f(omv):
            E = lambda zz: math.sqrt(omv * (1 + zz) ** 3 + OR + (1 - omv - OR))
            dmm, dhh = distances(E)
            def g(A):
                out = []
                for zi, q in zip(z, qty):
                    if q == "DM_over_rs":
                        out.append(A * dmm(zi))
                    elif q == "DH_over_rs":
                        out.append(A * dhh(zi))
                    else:
                        out.append((zi * (A * dmm(zi)) ** 2 * (A * dhh(zi))) ** (1 / 3))
                dd = np.array(out) - val
                return float(dd @ np.linalg.solve(cov, dd))
            r = minimize_scalar(g, bracket=(25.0, 30.0, 36.0), method="brent",
                                options=dict(xtol=1e-10))
            return float(r.fun), float(r.x)
        return f(om_)

    res = minimize_scalar(lambda o: profile(o)[0], bracket=(0.27, 0.30, 0.34),
                          method="brent", options=dict(xtol=1e-10))
    om_best = float(res.x)
    c2, A = profile(om_best)
    return c2, om_best, A


def main():
    z, val, qty, cov = load_desi()
    grid = [0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70,
            0.75, 0.80, 0.90, 1.00, 1.10]
    if len(sys.argv) > 1:
        grid = [float(x) for x in sys.argv[1:]]
    if not grid:
        raise ValueError("mass grid must contain at least one point")

    output_path = "/tmp/opencode/run/profile_m.json"
    rows = []
    CHI2_LCDM = None

    def save_snapshot(status, best=None, interval=None, errors=None):
        payload = {
            "status": status,
            "completed_points": len(rows),
            "expected_points": len(grid),
            "configuration": {"dc": 0.0, "branch": "B", "m_grid": grid},
            "lcdm": CHI2_LCDM,
            "errors": errors or [],
            "rows": rows,
        }
        if best is not None:
            payload["best"] = best
            payload["one_sigma_interval"] = interval
        write_json_atomic(output_path, payload)

    save_snapshot("running")

    print("=" * 74)
    print("САМОПРОВЕРКА: LCDM через тот же пайплайн")
    print("=" * 74)
    try:
        c_ld, om, A_ld = chi2_lcdm(0.2975, z, val, qty, cov)
        c_ld2, om2, A2 = chi2_lcdm(0.30, z, val, qty, cov)
    except Exception as e:
        error = f"LCDM control failed: {type(e).__name__}: {e}"
        save_snapshot("error", errors=[error])
        raise
    print(f"  Om=0.2975 фикс: chi2={c_ld:.3f}  A={A_ld:.4f}")
    print(f"  Om свободен:    Om={om2:.4f} chi2={c_ld2:.3f} A={A2:.4f}")
    print(f"  эталон:         Om=0.2975 chi2=10.27 A=29.5246")
    CHI2_LCDM = c_ld2
    control_ok = (
        all(math.isfinite(x) for x in (c_ld, om, A_ld, c_ld2, om2, A2))
        and abs(c_ld - 10.2710) < 1e-3
        and abs(om - 0.2975) < 1e-4
        and abs(A_ld - 29.5246) < 1e-3
        and abs(c_ld2 - 10.2710) < 1e-3
        and abs(om2 - 0.2975) < 1e-4
        and abs(A2 - 29.5246) < 1e-3
    )
    if not control_ok:
        error = (
            "LCDM control mismatch: "
            f"fixed=({om:.6g}, {c_ld:.6g}, {A_ld:.6g}), "
            f"profiled=({om2:.6g}, {c_ld2:.6g}, {A2:.6g})"
        )
        save_snapshot("error", errors=[error])
        raise RuntimeError(error)
        write_json_atomic(output_path, payload)

    print()
    print("=" * 74)
    print("ПРОФИЛЬ ПО МАССЕ, dc = 0")
    print("=" * 74)
    print(f"  {'m/H0':>6} {'M=1.68m':>9} {'w_eff(0)':>9} {'A':>8} {'chi2':>8} {'dchi2':>8}  t")
    guess = None
    for m in grid:
        t = time.time()
        try:
            r = S.node(m, 0.0, "B", guess=guess)
            guess = abs(r["phi_i"])
            c2, A = chi2_family(r, z, val, qty, cov)
        except Exception as e:
            error = f"m={m:g}: {type(e).__name__}: {e}"
            save_snapshot("error", errors=[error])
            raise
        if not all(math.isfinite(float(x)) for x in
                   (r["phi_i"], r["weff0"], r["R0"], c2, A)):
            error = f"m={m:g}: non-finite solver or fit result"
            save_snapshot("error", errors=[error])
            raise RuntimeError(error)
        rows.append(dict(m=m, M=2 ** 0.75 * m, weff=r["weff0"],
                         phi_i=r["phi_i"], A=A, chi2=c2, dchi2=c2 - CHI2_LCDM,
                         R0=r["R0"]))
        if len(rows) == 1:
            save_snapshot("partial")
        print(f"  {m:>6.2f} {2**0.75*m:>9.3f} {r['weff0']:>+9.4f} {A:>8.4f} "
              f"{c2:>8.3f} {c2-CHI2_LCDM:>+8.3f}  {time.time()-t:.0f}s", flush=True)

    best = min(rows, key=lambda x: x["chi2"])
    print()
    print(f"  минимум: m={best['m']:.2f} (M={best['M']:.3f}), "
          f"chi2={best['chi2']:.3f}, dchi2={best['dchi2']:+.3f}, "
          f"w_eff(0)={best['weff']:+.4f}")
    print(f"  LCDM:    chi2={CHI2_LCDM:.3f}")

    # 1 sigma по dchi2 = 1 относительно МИНИМУМА (не относительно LCDM)
    target = best["chi2"] + 1.0
    lo = hi = None
    for i in range(len(rows) - 1):
        a, b = rows[i], rows[i + 1]
        if (a["chi2"] - target) * (b["chi2"] - target) < 0:
            t = (target - a["chi2"]) / (b["chi2"] - a["chi2"])
            mm = a["m"] + t * (b["m"] - a["m"])
            if mm < best["m"]:
                lo = mm
            else:
                hi = mm
    print(f"  1 sigma (chi2_min+1 = {target:.3f}): m in "
          f"[{lo if lo else '?'}, {hi if hi else '?'}]")

    save_snapshot("complete", best=best,
                  interval={"lower": lo, "upper": hi, "delta_chi2": 1.0})
    print(f"\nсохранено: {output_path} ({len(rows)} узлов, status=complete)")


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


if __name__ == "__main__":
    main()
