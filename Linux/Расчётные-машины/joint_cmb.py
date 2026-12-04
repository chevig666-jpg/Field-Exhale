"""Совместный фит BAO + Planck с переносом eps(dc). Протокол — KANON.md §4.3.

ФИЗИКА. Канал dc связывает поле только с тёмной материей. Барионы
консервативны, поэтому

    omega_b(0) = omega_b(rec) = 0.02237          (переноса НЕТ)
    omega_c(rec) = omega_c(0) * (1 + eps) = 0.1200 (перенос ЕСТЬ)

Отсюда omega_b/omega_c СЕГОДНЯ уже не планковское: 0.1864*(1+eps).
Первая версия этого скрипта фиксировала отношение как в §4.1 и переносила
только omega_c — это давало omega_b = 0.02237/(1+eps) = 0.0212 при eps=5.5%,
то есть -7.8 sigma. Ошибка поймана до первого результата.

СИСТЕМА. Неизвестные (Omega_m, h); два уравнения:

    omega_c(0)*(1+eps) - 0.1200 = 0,   omega_c(0) = (Omega_m - Omega_b)*h^2
    h - h_BAO = 0,                     h_BAO = c/(A*r_d), A из фита BAO

Omega_b = 0.02237/h^2, Omega_c = Omega_m - Omega_b, Omega_phi(0) = 1-Omega_m-Omega_r.
eps берётся из того же узла, что и всё остальное (никаких замороженных величин).

Контроль: dc = 0 -> eps = 0 -> обязано воспроизвести §2.12 (0.3165 / 0.6706 / 10.596).

    python joint_cmb.py 0.9 0,0.03,0.06,0.10 B
    python joint_cmb.py 0.6,0.75,0.9 0,0.045,0.06,0.075 B 2

"""
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

C_KMS = 299792.458
RD = 147.09
WB = 0.02237          # omega_b, БЕЗ переноса
WC = 0.1200           # omega_c на рекомбинации
A_REC = 1.0 / 1100.0
CHI2_LCDM_PLANCK = 10.3484

OM_LO, OM_HI = 0.20, 0.45
H_LO, H_HI = 0.55, 0.80


def evalsys(om, h, m, dc, br, z, val, qty, cov, transfer=True):
    """Одна точка системы. Возвращает residuals и всё остальное."""
    ob = WB / (h * h)
    oc = om - ob
    if oc <= 1e-4 or ob <= 1e-4:
        raise ValueError(f"плохие плотности: ob={ob:.5f} oc={oc:.5f}")

    S.OPHI0 = 1.0 - om - S.OR0
    S.OB0 = ob
    r = S.node(m, dc, br)

    c2, A = P.chi2_family(r, z, val, qty, cov)
    hbao = C_KMS / (A * RD) / 100.0

    u_rec = S.state_at(r["_sol"], A_REC)[0]
    u_0 = S.state_at(r["_sol"], 1.0)[0]
    du = u_rec - u_0
    eps = math.exp(dc * du) - 1.0
    eps_eff = eps if transfer else 0.0

    wc0 = oc * h * h
    res = np.array([wc0 * (1.0 + eps_eff) - WC, h - hbao])
    return dict(om_m=om, h=h, ob=ob, oc=oc, eps=eps, eps_eff=eps_eff,
                wc0=wc0, wc_rec=wc0 * (1.0 + eps_eff), hbao=hbao,
                chi2=c2, A=A, du=du, weff0=r["weff0"], R0=r["R0"],
                res=res, m=m, dc=dc, branch=br)


def solve(m, dc, br, z, val, qty, cov, transfer=True, x0=(0.31, 0.68),
          tol=1e-5, itmax=8, verbose=True):
    """Ньютон по (Omega_m, h) с численным якобианом и демпфированием."""
    x = np.array(x0, dtype=float)
    for it in range(itmax):
        try:
            s0 = evalsys(x[0], x[1], m, dc, br, z, val, qty, cov, transfer)
        except Exception as e:
            if verbose:
                print(f"      итерация {it}: узел не считается ({str(e)[:40]})")
            x = x + np.array([-0.005, 0.0])
            continue
        f0 = s0["res"]
        if verbose:
            print(f"      итерация {it}: Om={x[0]:.4f} h={x[1]:.4f} "
                  f"eps={100*s0['eps']:+.2f}% "
                  f"r1={f0[0]:+.2e} r2={f0[1]:+.2e} chi2={s0['chi2']:.3f}",
                  flush=True)
        if np.max(np.abs(f0)) < tol:
            return s0

        dom, dh = 1e-4, 1e-4
        s1 = evalsys(x[0] + dom, x[1], m, dc, br, z, val, qty, cov, transfer)
        s2 = evalsys(x[0], x[1] + dh, m, dc, br, z, val, qty, cov, transfer)
        J = np.column_stack(((s1["res"] - f0) / dom, (s2["res"] - f0) / dh))

        try:
            dx = np.linalg.solve(J, -f0)
        except np.linalg.LinAlgError:
            dx = np.array([-f0[0], -f0[1]])

        # демпфирование: шаг не больше 0.02 по Omega_m и 0.01 по h
        scale = min(1.0, 0.02 / max(abs(dx[0]), 1e-12),
                    0.01 / max(abs(dx[1]), 1e-12))
        xn = x + scale * dx
        if not (OM_LO < xn[0] < OM_HI):
            xn[0] = min(max(xn[0], OM_LO + 1e-3), OM_HI - 1e-3)
        if not (H_LO < xn[1] < H_HI):
            xn[1] = min(max(xn[1], H_LO + 1e-3), H_HI - 1e-3)
        x = xn

    # не сошлось — вернуть последнюю точку с пометкой
    s0["res"] = np.array([np.nan, np.nan])
    s0["converged"] = False
    return s0


def solve_profile_point(args, verbose=False):
    m, dc, br, z, val, qty, cov = args
    r = solve(m, dc, br, z, val, qty, cov, transfer=True, verbose=verbose)
    r["m"], r["dc"] = m, dc
    r["dchi2"] = r["chi2"] - CHI2_LCDM_PLANCK
    r["res"] = [float(x) for x in r["res"]]
    required = ("om_m", "h", "chi2", "dchi2", "eps", "wc0", "wc_rec",
                "hbao", "A", "weff0", "R0")
    r["converged"] = bool(
        r.get("converged", True)
        and len(r["res"]) == 2
        and np.all(np.isfinite(r["res"]))
        and all(np.isfinite(r[key]) for key in required)
    )
    return r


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


def main():
    masses = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [0.9]
    dcs = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [0.0, 0.03, 0.06]
    br = sys.argv[3] if len(sys.argv) > 3 else "B"
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    if workers < 1:
        raise ValueError("workers must be at least 1")

    z, val, qty, cov = P.load_desi()
    path = "/tmp/opencode/run/joint_cmb.json"
    expected_points = len(masses) * len(dcs)
    configuration = {
        "masses": masses,
        "dcs": dcs,
        "branch": br,
        "a_rec": A_REC,
        "omega_b": WB,
        "omega_c_rec": WC,
        "workers": workers,
    }

    print("=" * 78)
    print("КОНТРОЛЬ: dc = 0, eps = 0 -> §2.12 (Omega_m=0.3165, h=0.6706, chi2=10.5957)")
    print("=" * 78)
    try:
        ctl = solve(0.9, 0.0, br, z, val, qty, cov, transfer=False)
    except Exception as e:
        write_json_atomic(path, {
            "status": "error",
            "phase": "lcdm_control",
            "completed_points": 0,
            "expected_points": expected_points,
            "configuration": configuration,
            "errors": [f"{type(e).__name__}: {e}"],
            "rows": [],
        })
        raise
    control_residuals = np.asarray(ctl.get("res", []), dtype=float)
    control_values = (ctl["om_m"], ctl["h"], ctl["chi2"])
    ok = (
        ctl.get("converged", True)
        and control_residuals.size == 2
        and np.all(np.isfinite(control_residuals))
        and np.all(np.isfinite(control_values))
        and abs(ctl["om_m"] - 0.3165) < 2e-3
        and abs(ctl["h"] - 0.6706) < 2e-3
        and abs(ctl["chi2"] - 10.5957) < 1e-2
    )
    print(f"  -> Om={ctl['om_m']:.4f}  h={ctl['h']:.4f}  chi2={ctl['chi2']:.4f}  "
          f"{'СОВПАЛО' if ok else '⛔ НЕ СОВПАЛО'}")
    if not ok:
        print("  дальше не идём: ошибка в системе, а не в модели")
        write_json_atomic(path, {
            "status": "error",
            "phase": "lcdm_control",
            "completed_points": 0,
            "expected_points": expected_points,
            "configuration": configuration,
            "errors": ["LCDM control did not match §2.12"],
            "rows": [],
        })
        raise SystemExit(1)

    print()
    print("=" * 78)
    print("СОВМЕСТНЫЙ ФИТ: omega_b = 0.02237 (без переноса), "
          "omega_c(rec) = 0.1200 (с переносом)")
    print("=" * 78)
    print(f"  {'m':>5} {'dc':>5} {'Omega_m':>8} {'h':>7} {'eps':>8} "
          f"{'wc0':>8} {'chi2':>8} {'dchi2':>8} {'w_eff0':>8} {'сход':>5}")
    print("  " + "-" * 80)

    rows = []
    ctl["m"], ctl["dc"] = 0.9, 0.0
    ctl["dchi2"] = ctl["chi2"] - CHI2_LCDM_PLANCK
    ctl["converged"] = ctl.get("converged", True) and not np.isnan(ctl["res"][0])
    ctl["res"] = [float(x) for x in ctl["res"]]
    tasks = []
    for m in masses:
        for dc in dcs:
            if dc == 0.0 and abs(m - 0.9) < 1e-9:
                rows.append(ctl)
                continue
            tasks.append((m, dc, br, z, val, qty, cov))

    def save_snapshot(status, errors=None):
        payload = {
            "status": status,
            "completed_points": len(rows),
            "expected_points": expected_points,
            "configuration": configuration,
            "errors": errors or [],
            "rows": sorted(rows, key=lambda r: (r["dc"], r["m"])),
        }
        write_json_atomic(path, payload)

    save_snapshot("running")

    def run_batch(batch, pool=None):
        batch_rows, errors = [], []
        if pool is None:
            for task in batch:
                m, dc = task[:2]
                print(f"  --- m={m:g}, dc={dc:g} ---", flush=True)
                try:
                    r = solve_profile_point(task, verbose=True)
                except Exception as e:
                    errors.append(f"m={m:g}, dc={dc:g}: {type(e).__name__}: {e}")
                    continue
                batch_rows.append(r)
        else:
            future_tasks = {pool.submit(solve_profile_point, task): task for task in batch}
            for future in as_completed(future_tasks):
                m, dc = future_tasks[future][:2]
                try:
                    batch_rows.append(future.result())
                except Exception as e:
                    errors.append(f"m={m:g}, dc={dc:g}: {type(e).__name__}: {e}")

        rows.extend(batch_rows)
        for r in batch_rows:
            print(f"  {r['m']:>5.2f} {r['dc']:>5.2f} {r['om_m']:>8.4f} "
                  f"{r['h']:>7.4f} {100*r['eps']:>+7.2f}% {r['wc0']:>8.5f} "
                  f"{r['chi2']:>8.3f} {r['dchi2']:>+8.3f} {r['weff0']:>+8.4f} "
                  f"{'да' if r['converged'] else 'НЕТ':>5}", flush=True)
        errors.extend(
            f"m={r['m']:g}, dc={r['dc']:g}: solver did not converge"
            for r in batch_rows if not r["converged"]
        )
        return errors

    if workers == 1:
        batches = [tasks[i:i + 1] for i in range(len(tasks))]
        for batch_index, batch in enumerate(batches):
            errors = run_batch(batch)
            if batch_index == 0 or errors:
                save_snapshot("error" if errors else "partial", errors)
            if errors:
                raise RuntimeError("point batch failed; see partial JSON for details")
    else:
        print(f"  Независимые узлы: {len(tasks)}, workers={workers}", flush=True)
        with ProcessPoolExecutor(max_workers=workers) as pool:
            batches = [tasks[i:i + workers] for i in range(0, len(tasks), workers)]
            for batch_index, batch in enumerate(batches):
                errors = run_batch(batch, pool)
                if batch_index == 0 or errors:
                    save_snapshot("error" if errors else "partial", errors)
                if errors:
                    raise RuntimeError("point batch failed; see partial JSON for details")

    good = [r for r in rows if r["converged"]]
    if len(good) != expected_points:
        save_snapshot("error", ["result count does not match expected point count"])
        raise RuntimeError("incomplete point grid; JSON remains marked as error")
    if good:
        b = min(good, key=lambda r: r["chi2"])
        print()
        print(f"  лучший: m = {b['m']:.2f}, dc = {b['dc']:.2f}, "
              f"Omega_m = {b['om_m']:.4f}, h = {b['h']:.4f}, "
              f"eps = {100*b['eps']:+.2f}%, chi2 = {b['chi2']:.3f}")
        print(f"  к LCDM (10.348): {b['dchi2']:+.3f}   "
              f"до BAO-оптимума 0.2975: {b['om_m']-0.2975:+.4f}")
        k = 2 + (1 if b["dc"] != 0.0 else 0)
        print(f"  AIC: LCDM {CHI2_LCDM_PLANCK+2:.2f}   "
              f"семья {b['chi2']+2*k:.2f}   "
              f"разница {b['chi2']+2*k-(CHI2_LCDM_PLANCK+2):+.2f}")

        save_snapshot("complete")
        print(f"\nсохранено: {path} ({len(good)} узлов, status=complete)")


if __name__ == "__main__":
    main()
