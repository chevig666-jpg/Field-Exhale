"""Вердикт G4-r2 (16.12.2026): сошедшийся семейный блок 2708.

Датированная поправка к G4 пререгистрации 13.12.2026 и пререгистрации
2.15: архив 2508 численно несостоятелен (стоп 10^-8 сработал, 18/20
индексов > 1e-8, максимум 2,589e-3), поэтому он не используется как
численный эталон нового блока.  Порог 10^-8 не меняется: G4-r2 сверяет
новый блок с замороженным сошедшимся эталоном ref_R10 на фиксированных
20 индексах на общих столбцах l=2..2508 (TH/EH <= 1e-8, PH <= 5e-4),
а также проверяет категорические метаданные, полноту всех 2267 точек,
исключение 87-89 и согласованность файла зон nfev.

Скрипт не пересчитывает ODE и не обновляет пороги.  Выход — JSON и CSV
в --out-dir; при любом несоответствии ВЕРДИКТ FAIL/STOP.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OPT_DIR = HERE.parent
LINUX_ROOT = HERE.parents[2]

EXPECTED = dict(
    tag="family_l2708_20261216_r2",
    lmax=2708,
    n_uniform=10000,
    a_tc=1.0 / 20001.0,
    a_start=1e-6,
    solver="cand_R9_tc1e11",
    bg_sha256="cc0646e575cfff485dbe1cd51ecd9fa1d914ed64721662aafdda3f05e3b02cf1",
    grid_sha256="581b22d5d6c563b253218fb1e99cb9675311447aa059e7f052d0f60ff67e7fc3",
    th_sha256="09b29f517a0f584802a27ff1b0c0535d0c6120b2255f392a84b4b3ba39ba0062",
    proj_sha256="c538daae31ac547d659807577febc578211aa67f06c353d7fca9cf0e77f3c10b",
    cmb_sha256="424d957199707adae338c02a4489b367fae42b50b05271eb8bfcd15835693b08",
)
EXCLUDED = (87, 88, 89)
FIXED_INDICES = (0, 5, 21, 37, 53, 69, 85, 86, 90, 101,
                 117, 133, 149, 165, 181, 197, 213, 500, 1000, 2266)
REF_LMAX = 2508
REF_SHA256 = "20b46cb493b33a850f4ebc7274222c1890c38a65aeed174203df77d00bd4a5d3"
TH_TOL = 1e-8
EH_TOL = 1e-8
PH_TOL = 5e-4


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def scalar(x):
    return np.asarray(x).ravel()[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", required=True, help="слитый чекпоинт блока")
    ap.add_argument("--zones", required=True, help="weyl_zones_<tag>.json")
    ap.add_argument("--ref", required=True, help="замороженный ref_R10 npz")
    ap.add_argument("--grid",
                    default=str(OPT_DIR / "grid_step1_khybrid_lowk_k03_2267.npy"))
    ap.add_argument("--out-dir", default=str(LINUX_ROOT / "Данные-КМВ"))
    ap.add_argument("--expected-tag", default=EXPECTED["tag"])
    ap.add_argument("--expected-solver", default=EXPECTED["solver"])
    ap.add_argument("--expected-th-sha256", default=EXPECTED["th_sha256"])
    ap.add_argument("--expected-proj-sha256", default=EXPECTED["proj_sha256"])
    ap.add_argument("--expected-cmb-sha256", default=EXPECTED["cmb_sha256"])
    ap.add_argument("--expected-bg-sha256", default=EXPECTED["bg_sha256"])
    ap.add_argument("--expected-grid-sha256", default=EXPECTED["grid_sha256"])
    ap.add_argument("--expected-ref-sha256", default=REF_SHA256)
    ap.add_argument("--skip-ref-hash", action="store_true",
                    help="только для синтетического самотеста")
    args = ap.parse_args()

    t0 = time.monotonic()
    new_path = Path(args.new)
    zones_path = Path(args.zones)
    ref_path = Path(args.ref)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with np.load(new_path, allow_pickle=True) as z:
        new = {k: z[k] for k in z.files}
    with np.load(ref_path, allow_pickle=True) as z:
        ref = {k: z[k] for k in z.files}
    zones = json.loads(zones_path.read_text())
    grid_path = Path(args.grid)
    grid = np.asarray(np.load(grid_path), dtype=np.float64)

    meta = {}
    problems = []

    def check(name, actual, expected, *, isclose=False, atol=0.0):
        if isclose:
            ok = bool(np.isclose(float(actual), float(expected),
                                 rtol=0.0, atol=atol))
        else:
            ok = str(actual) == str(expected)
        meta[name] = dict(actual=actual, expected=expected, ok=ok)
        if not ok:
            problems.append(f"meta {name}: {actual!r} != {expected!r}")

    expected = dict(
        tag=args.expected_tag,
        solver=args.expected_solver,
        bg_sha256=args.expected_bg_sha256,
        grid_sha256=args.expected_grid_sha256,
        th_sha256=args.expected_th_sha256,
        proj_sha256=args.expected_proj_sha256,
        cmb_sha256=args.expected_cmb_sha256,
    )
    for key in ("tag", "solver", "bg_sha256", "grid_sha256",
                "th_sha256", "proj_sha256", "cmb_sha256"):
        if key not in new:
            problems.append(f"в чекпоинте нет поля {key}")
            meta[key] = dict(actual=None, expected=expected[key], ok=False)
        else:
            check(key, str(scalar(new[key])), expected[key])
    if "lmax" in new:
        check("lmax", int(scalar(new["lmax"])), EXPECTED["lmax"])
    else:
        problems.append("в чекпоинте нет lmax")
    if "n_uniform" in new:
        check("n_uniform", int(scalar(new["n_uniform"])),
              EXPECTED["n_uniform"])
    else:
        problems.append("в чекпоинте нет n_uniform")
    if "a_tc" in new:
        check("a_tc", float(scalar(new["a_tc"])), EXPECTED["a_tc"],
              isclose=True, atol=1e-18)
    else:
        problems.append("в чекпоинте нет a_tc")
    if "a_start" in new:
        check("a_start", float(scalar(new["a_start"])), EXPECTED["a_start"],
              isclose=True, atol=1e-18)
    else:
        problems.append("в чекпоинте нет a_start")
    grid_file_sha = sha256_file(grid_path)
    check("grid_file_sha256", grid_file_sha, args.expected_grid_sha256)

    lmax = int(scalar(new.get("lmax", 0)))
    nkx = len(grid)
    expected_shape = (nkx, lmax - 1) if lmax >= 2 else (0, 0)
    for key in ("TH", "EH", "PH", "done", "ks", "nfev_tc", "nfev_full"):
        if key not in new:
            problems.append(f"в чекпоинте нет поля {key}")
    if not problems:
        for key in ("TH", "EH", "PH"):
            if tuple(new[key].shape) != expected_shape:
                problems.append(
                    f"{key}.shape={new[key].shape}, ожидалось {expected_shape}")
            if not np.all(np.isfinite(new[key])):
                problems.append(f"{key} содержит non-finite")
        if not np.array_equal(np.asarray(new["ks"], dtype=float), grid):
            problems.append("ks чекпоинта не совпадает с сеткой бит-в-бит")
        done = np.asarray(new["done"], dtype=bool)
        if done.shape != (nkx,) or not np.all(done):
            problems.append(
                f"done: shape={done.shape}, не все True "
                f"({int(done.sum())}/{nkx})")
        ntc = np.asarray(new["nfev_tc"], dtype=np.int64)
        nfu = np.asarray(new["nfev_full"], dtype=np.int64)
        if ntc.shape != (nkx,) or nfu.shape != (nkx,):
            problems.append("nfev_tc/nfev_full неверной формы")
        non_excluded = np.array(
            [i for i in range(nkx) if i not in EXCLUDED], dtype=int)
        for i in EXCLUDED:
            if i >= nkx:
                problems.append(f"исключённый индекс {i} вне сетки")
                continue
            for key in ("TH", "EH", "PH"):
                if np.any(new[key][i] != 0.0):
                    problems.append(
                        f"исключённая строка {i} в {key} не нулевая")
            if int(ntc[i]) != 0 or int(nfu[i]) != 0:
                problems.append(
                    f"исключённая строка {i} имеет nfev={ntc[i]}/{nfu[i]}")
        for key in ("TH", "EH", "PH"):
            if np.any(new[key][non_excluded] == 0.0):
                # отдельные нули в физическом спектре допустимы только
                # как редкие; проверяем, что строка не вся нулевая
                zero_rows = np.flatnonzero(
                    np.all(new[key][non_excluded] == 0.0, axis=1))
                if len(zero_rows):
                    problems.append(
                        f"{key}: полностью нулевые неисключённые строки "
                        f"{non_excluded[zero_rows[:5]].tolist()}")
        nsum = (ntc + nfu)[non_excluded]
        if np.any(nsum <= 0):
            bad = non_excluded[nsum <= 0]
            problems.append(
                f"nfev<=0 у неисключённых индексов {bad[:10].tolist()}")

        # Согласованность файла зон с чекпоинтом.
        if zones.get("tag") != str(scalar(new["tag"])):
            problems.append(
                f"zones.tag={zones.get('tag')!r} != tag чекпоинта "
                f"{scalar(new['tag'])!r}")
        if sorted(int(x) for x in zones.get("excluded", [])) != list(EXCLUDED):
            problems.append(
                f"zones.excluded={zones.get('excluded')} != {list(EXCLUDED)}")
        if "indices" not in zones or "nfev" not in zones:
            problems.append("в файле зон нет indices/nfev")
        else:
            zidx = np.asarray(zones["indices"], dtype=np.int64)
            znfev = np.asarray(zones["nfev"], dtype=np.int64)
            if not np.array_equal(zidx, non_excluded):
                problems.append(
                    f"zones.indices не равны всем неисключённым индексам "
                    f"(len {len(zidx)} vs {len(non_excluded)})")
            if len(znfev) != len(zidx) or zidx.shape != znfev.shape:
                problems.append("zones.nfev не совпадает по длине с indices")
            elif not np.array_equal(znfev, nsum.astype(np.int64)):
                bad = np.flatnonzero(znfev != nsum.astype(np.int64))[:5]
                problems.append(
                    f"zones.nfev не совпадает с nfev_tc+nfev_full "
                    f"в {len(bad)}+ точках, первые {zidx[bad].tolist()}")
            if "n_points" in zones and int(zones["n_points"]) != len(zidx):
                problems.append(
                    f"zones.n_points={zones['n_points']} != {len(zidx)}")
            if len(nsum):
                med = float(np.median(nsum))
                p90 = float(np.percentile(nsum, 90))
                stable = int(np.sum(nsum > 3.0 * med))
                if "median_nfev" in zones and not np.isclose(
                        float(zones["median_nfev"]), med, rtol=0, atol=1e-9):
                    problems.append(
                        f"zones.median_nfev={zones['median_nfev']} != {med}")
                if "p90_nfev" in zones and not np.isclose(
                        float(zones["p90_nfev"]), p90, rtol=0, atol=1e-9):
                    problems.append(
                        f"zones.p90_nfev={zones['p90_nfev']} != {p90}")
                if "n_stable" in zones and int(zones["n_stable"]) != stable:
                    problems.append(
                        f"zones.n_stable={zones['n_stable']} != {stable}")
                if "trigger_v2" in zones and bool(zones["trigger_v2"]) != (
                        float(nsum.max()) < 3.0 * med):
                    problems.append("zones.trigger_v2 не согласован с nfev")

    # Замороженный эталон.
    ref_sha = sha256_file(ref_path)
    if not args.skip_ref_hash:
        check("ref_sha256", ref_sha, args.expected_ref_sha256)
    ref_indices = tuple(int(x) for x in ref["indices"])
    if ref_indices != FIXED_INDICES:
        problems.append(f"индексы эталона не те: {ref_indices}")
    if int(scalar(ref["lmax"])) != REF_LMAX:
        problems.append(f"lmax эталона {scalar(ref['lmax'])} != {REF_LMAX}")
    if int(scalar(ref["n_uniform"])) != EXPECTED["n_uniform"]:
        problems.append("n_uniform эталона не тот")
    if str(scalar(ref["mode"])) != "ref_R10":
        problems.append(f"режим эталона {scalar(ref['mode'])} != ref_R10")
    for key in ("bg_sha256", "grid_sha256"):
        if str(scalar(ref[key])) != args.__dict__[f"expected_{key}"]:
            problems.append(f"{key} эталона не совпадает с чекпоинтом")
    ncol = REF_LMAX - 1
    for key in ("th", "eh", "ph"):
        if ref[key].shape != (len(FIXED_INDICES), ncol):
            problems.append(f"ref.{key}.shape={ref[key].shape}")
        if not np.all(np.isfinite(ref[key])):
            problems.append(f"ref.{key} содержит non-finite")

    rows = []
    numeric = {}
    can_compare = (
        all(k in new and tuple(new[k].shape) == expected_shape
            for k in ("TH", "EH", "PH"))
        and all(k in ref and tuple(ref[k].shape) == (len(FIXED_INDICES), ncol)
                for k in ("th", "eh", "ph"))
        and tuple(int(x) for x in ref.get("indices", ())) == FIXED_INDICES
    )
    for fld, ref_fld, tol in (("TH", "th", TH_TOL),
                              ("EH", "eh", EH_TOL),
                              ("PH", "ph", PH_TOL)):
        if not can_compare:
            numeric[ref_fld] = dict(
                max_rel=float("nan"), index=None, threshold=tol,
                pass_=False)
            continue
        worst = (-1.0, None)
        for j, idx in enumerate(FIXED_INDICES):
            cur = np.asarray(new[fld][idx, :ncol], dtype=float)
            rf = np.asarray(ref[ref_fld][j], dtype=float)
            denom = float(np.max(np.abs(rf)))
            r = float(np.max(np.abs(cur - rf)) / denom) if denom else float("inf")
            if worst[1] is None or r > worst[0]:
                worst = (r, idx)
            if fld == "TH":
                rows.append(dict(
                    index=idx,
                    k_mpc=float(grid[idx]) if idx < nkx else float("nan"),
                    th_rel=r))
            else:
                for row in rows:
                    if row["index"] == idx:
                        row[ref_fld + "_rel"] = r
                        break
        numeric[ref_fld] = dict(
            max_rel=worst[0], index=worst[1], threshold=tol,
            pass_=bool(np.isfinite(worst[0]) and worst[0] <= tol),
        )
        if not numeric[ref_fld]["pass_"]:
            problems.append(
                f"{fld} max_rel={worst[0]:.6g} (i={worst[1]}) > {tol}")

    verdict = "PASS" if not problems else "FAIL"
    tag = str(meta.get("tag", {}).get("actual", "unknown"))
    summary = dict(
        gate="G4-r2_20261216",
        verdict=verdict,
        problems=problems,
        tag=tag,
        meta=meta,
        ref=dict(path=str(ref_path), sha256=ref_sha,
                 mode=str(scalar(ref["mode"])), lmax=REF_LMAX,
                 n_indices=len(FIXED_INDICES), n_columns=ncol),
        numeric=numeric,
        excluded=list(EXCLUDED),
        rows=int(nkx),
        zones=dict(tag=zones.get("tag"), n_points=zones.get("n_points"),
                   median_nfev=zones.get("median_nfev"),
                   p90_nfev=zones.get("p90_nfev"),
                   n_stable=zones.get("n_stable"),
                   trigger_v2=zones.get("trigger_v2")),
        new_file=dict(path=str(new_path), sha256=sha256_file(new_path),
                      size_bytes=new_path.stat().st_size),
        elapsed_s=time.monotonic() - t0,
    )
    stem = f"weyl_gate_g4r2_{tag}"
    js = out_dir / (stem + "_verdict.json")
    csv = out_dir / (stem + "_points.csv")
    js.write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
    with csv.open("w") as f:
        f.write("index,k_mpc,th_rel,eh_rel,ph_rel\n")
        for row in rows:
            f.write(f"{row['index']},{row['k_mpc']:.12g},"
                    f"{row['th_rel']:.6e},{row['eh_rel']:.6e},"
                    f"{row['ph_rel']:.6e}\n")

    print(f"G4-r2: {new_path.name}")
    for key in ("tag", "solver", "lmax", "n_uniform", "a_tc", "a_start",
                "bg_sha256", "grid_sha256", "th_sha256", "proj_sha256",
                "cmb_sha256", "ref_sha256"):
        item = meta[key]
        print(f"  meta {key}: {'OK' if item['ok'] else 'FAIL'} "
              f"({str(item['actual'])[:24]}…)")
    print(f"  эталон {ref_path.name}: sha256={ref_sha[:16]}…, "
          f"{len(FIXED_INDICES)} индексов, {ncol} столбцов l=2..{REF_LMAX}")
    for ref_fld in ("th", "eh", "ph"):
        item = numeric[ref_fld]
        print(f"  {ref_fld.upper()}: max_rel={item['max_rel']:.3e} "
              f"(i={item['index']}), порог {item['threshold']:.1e} -> "
              f"{'PASS' if item['pass_'] else 'FAIL'}")
    if problems:
        print("проблемы:")
        for p in problems:
            print("  -", p)
    print("ВЕРДИКТ:", verdict)
    print(f"выгрузка: {js} ; {csv}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
