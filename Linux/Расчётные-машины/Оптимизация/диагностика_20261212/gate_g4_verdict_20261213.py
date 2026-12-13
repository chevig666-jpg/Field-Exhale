"""Вердикт G4: 2267 точек, новый чекпоинт против производственного архива.

Правила заморожены в prereg_weyl_gate_20261213.md (G4 + v1.2 + v1.4):

  meta (категорическое, до чисел): th_sha256 из замороженной пары,
    bg_sha256, sha сетки, solver, a_tc, a_start, n_uniform — точно;
    lmax_new >= lmax_old;
  зоны — из файла weyl_zones_<tag>.json, который прогон пишет до r_i
    (nfev точки = nfev_tc + nfev_full; стойкая зона nfev > 3*median);
  r_i = max_l |TH_new - TH_old| / max_l |TH_old| по первым lmax_old-1
    столбцам, по каждой точке;
  PASS r_i <= 1e-6; FLAG 1e-6 < r_i <= 1e-4 в стойкой зоне и
    delta_tol >= r_i/3; иначе FAIL; > 113 флагов — FAIL.

delta_tol для FLAG считается здесь же: точка решается повторно с
rtol1=1e-12, atol1=1e-16 (остальное как в производстве), и
delta_tol = max|TH_tight - TH_new|/max|TH_old|.  Без этого FLAG не
выдаётся — правило требует собственный разброс точки.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M
import cmb11b_cl as C

TH_PAIR = {"f8e28a79dc3c6de4b8d3a6d9266f9c2154ab85606d79abdc3c1ce56f28e6941e",
           "20ba6708d2184cbd06d323fac10736fbfb42584f25968663101509ccecb744f2"}
EXCLUDED = {87, 88, 89}
MAX_FLAGS = 113


def pulse(msg):
    print(f"[пульс {time.time()-T0:7.1f} с] {msg}", flush=True)


def meta(new, old, args):
    """Категорические проверки. Возвращает список строк отчёта."""
    lines = []
    problems = []
    if "th_sha256" not in new.files:
        problems.append("новый чекпоинт не несёт th_sha256")
    else:
        th_new = str(new["th_sha256"])
        if th_new not in TH_PAIR:
            problems.append(f"th_sha256 нового кода {th_new} вне пары")
        lines.append(f"th_sha256 новый: {th_new}")
    if "th_sha256" in old.files:
        th_old = str(old["th_sha256"])
        lines.append(f"th_sha256 архив: {th_old}")
        if th_old != "f8e28a79dc3c6de4b8d3a6d9266f9c2154ab85606d79abdc3c1ce56f28e6941e":
            problems.append("th_sha256 архива не тот, что зарегистрирован")
    else:
        lines.append("th_sha256 архив: нет поля, восстановлен из git = "
                     "f8e28a79…6941e")

    for key, expect in (("bg_sha256", args.old_bg_sha256),
                        ("grid_sha256", args.old_grid_sha256)):
        if key not in new.files:
            problems.append(f"новый чекпоинт не несёт {key}")
            continue
        if key in old.files and str(old[key]) != str(new[key]):
            problems.append(f"{key}: архив {old[key]} != новый {new[key]}")
        elif key not in old.files:
            if expect is None:
                lines.append(f"{key}: в архиве нет, ожидание не задано")
            elif str(new[key]) != expect:
                problems.append(f"{key}: {new[key]} != ожидаемого {expect}")
            else:
                lines.append(f"{key}: архив без поля, сверено с эталоном")
        else:
            lines.append(f"{key}: совпало")

    for key in ("solver", "a_tc", "a_start", "n_uniform"):
        if key not in old.files:
            lines.append(f"{key}: в архиве нет поля")
        elif str(np.asarray(new[key]).ravel()[0]) != str(
                np.asarray(old[key]).ravel()[0]):
            problems.append(f"{key}: {new[key]} != {old[key]}")
        else:
            lines.append(f"{key}: совпало ({new[key]})")

    if int(new["lmax"]) < int(old["lmax"]):
        problems.append(f"lmax_new {int(new['lmax'])} < lmax_old "
                        f"{int(old['lmax'])}")
    else:
        lines.append(f"lmax: {int(new['lmax'])} >= {int(old['lmax'])}")
    return lines, problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", required=True)
    ap.add_argument("--old", required=True,
                    default="cmb11b_checkpoint_family_l2508_20261212.npz")
    ap.add_argument("--zones", required=True)
    ap.add_argument("--bg-tag", default="family_m09_dc006_ai1e8")
    ap.add_argument("--physical-bg", action="store_true", default=True)
    ap.add_argument("--a-tc", type=float, default=1.0 / 20001.0)
    ap.add_argument("--a-start", type=float, default=1e-6)
    ap.add_argument("--old-bg-sha256", default=None)
    ap.add_argument("--old-grid-sha256", default=None)
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()

    new = np.load(args.new)
    old = np.load(args.old)
    zones = json.loads(Path(args.zones).read_text())
    root = Path(M.RUN)
    out_dir = Path(args.out_dir) if args.out_dir else root

    lines, problems = meta(new, old, args)
    for line in lines:
        print("meta:", line, flush=True)
    if problems:
        for p in problems:
            print("meta FAIL:", p, flush=True)
        print("ВЕРДИКТ: STOP (meta)", flush=True)
        return 2

    tag = str(new["tag"])
    lmax_old = int(old["lmax"])
    ncol = lmax_old - 1
    if int(new["lmax"]) < lmax_old:
        raise SystemExit("lmax новый меньше архива")
    if zones["tag"] != tag:
        raise SystemExit(f"файл зон от тега {zones['tag']}, а прогон {tag}")
    med = float(zones["median_nfev"])
    thr = 3.0 * med
    nfev = np.asarray(zones["nfev"], dtype=float)
    zidx = np.asarray(zones["indices"])
    nfev_by_index = dict(zip(zidx.tolist(), nfev.tolist()))

    ks = old["ks"]
    done = new["done"].astype(bool)
    rows = int(len(ks))
    r = np.full(rows, np.nan)
    nfv = np.full(rows, np.nan)
    zone = np.array(["нет"] * rows, dtype=object)
    missing = []
    t0 = time.monotonic()
    for i in range(rows):
        if i in EXCLUDED:
            zone[i] = "исключена"
            continue
        if not done[i]:
            missing.append(i)
            continue
        ref = old["TH"][i][:ncol]
        cur = new["TH"][i][:ncol]
        r[i] = np.max(np.abs(cur - ref)) / np.max(np.abs(ref))
        nfv[i] = nfev_by_index.get(i, np.nan)
        if np.isnan(nfv[i]):
            missing.append(i)
            zone[i] = "нет nfev"
        else:
            zone[i] = "стойкая" if nfv[i] > thr else "спокойная"
    pulse(f"r_i по {rows} точкам, медиана nfev={med:.0f}, "
          f"граница {thr:.0f}, стойких {int(np.sum(zone == 'стойкая'))}")

    tier = np.array(["PASS"] * rows, dtype=object)
    flag_idx = []
    for i in range(rows):
        if zone[i] in ("исключена", "нет nfev") or np.isnan(r[i]):
            tier[i] = "FAIL"
        elif r[i] <= 1e-6:
            tier[i] = "PASS"
        elif r[i] <= 1e-4 and zone[i] == "стойкая":
            tier[i] = "FLAG?"
            flag_idx.append(i)
        else:
            tier[i] = "FAIL"

    C.initialize_worker(args.bg_tag, M.make_grid(), int(new["n_uniform"]),
                        "LSODA", args.a_tc, args.physical_bg, args.a_start)
    pulse(f"флагер: {len(flag_idx)} кандидатов, фон {args.bg_tag}")
    delta = np.full(rows, np.nan)
    for j, i in enumerate(flag_idx):
        k_mpc = float(ks[i])
        k = k_mpc / M.h0()
        y = M.solve_k(k, C._WORKER_BG, C._WORKER_N, rtol1=1e-12,
                      atol1=1e-16)
        src = M.source_grid(k, y, C._WORKER_BG, C._WORKER_N)
        th = M.theta_l_uniform(src, lmax_old, k,
                               n_uniform=C._WORKER_N_UNIFORM)
        delta[i] = (np.max(np.abs(th - new["TH"][i][:ncol]))
                    / np.max(np.abs(old["TH"][i][:ncol])))
        tier[i] = "FLAG" if delta[i] >= r[i] / 3.0 else "FAIL"
        pulse(f"флаг {j+1}/{len(flag_idx)}: i={i}, r={r[i]:.2e}, "
              f"delta_tol={delta[i]:.2e}")

    n_flags = int(np.sum(tier == "FLAG"))
    n_fail = int(np.sum(tier == "FAIL"))
    verdict = "PASS"
    if missing:
        verdict = "FAIL"
    if n_fail or n_flags > MAX_FLAGS:
        verdict = "FAIL"

    csv = out_dir / f"weyl_gate_flags_{tag}.csv"
    with csv.open("w") as f:
        f.write("i,k,zone,nfev,r_i,delta_tol,tier\n")
        for i in range(rows):
            f.write(f"{i},{float(ks[i]):.10g},{zone[i]},"
                    f"{'' if np.isnan(nfv[i]) else int(nfv[i])},"
                    f"{'' if np.isnan(r[i]) else f'{r[i]:.6e}'},"
                    f"{'' if np.isnan(delta[i]) else f'{delta[i]:.6e}'},"
                    f"{tier[i]}\n")
    summary = dict(tag=tag, rows=rows, excluded=sorted(EXCLUDED),
                   missing=missing, median_nfev=med, stable_threshold=thr,
                   n_stable=int(np.sum(zone == "стойкая")),
                   n_pass=int(np.sum(tier == "PASS")),
                   n_flag=n_flags, n_fail=n_fail,
                   max_r=float(np.nanmax(r)), verdict=verdict,
                   th_sha256=str(new["th_sha256"]),
                   csv=str(csv))
    js = out_dir / f"weyl_gate_verdict_{tag}.json"
    js.write_text(json.dumps(summary, indent=1))
    print(f"\nточек {rows}, исключено {sorted(EXCLUDED)}, "
          f"нет данных {len(missing)}")
    print(f"max r_i = {np.nanmax(r):.3e}; стойких {summary['n_stable']}, "
          f"флагов {n_flags}, FAIL {n_fail}")
    for i in np.argsort(-np.nan_to_num(r, nan=-1))[:5]:
        print(f"  i={i:5d} k={float(ks[i]):.6g} {zone[i]} "
              f"nfev={'' if np.isnan(nfv[i]) else int(nfv[i])} "
              f"r={r[i]:.3e} {tier[i]}")
    print("ВЕРДИКТ:", verdict)
    print("выгрузка:", csv, js)
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    T0 = time.monotonic()
    sys.exit(main())
