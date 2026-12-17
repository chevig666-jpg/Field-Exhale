"""Проверка dc=0-контроля (17.12.2026): здоровье, P1-метрика против нового
линейного CAMB-эталона, выбранные k-отношения PH.

Запуск после merge хвоста (из любого каталога):
  python3 .../check_dc000_product_20261217.py \
    --block-checkpoint Linux/Данные-КМВ/cmb11b_checkpoint_dc000_l2708_20261217.npz \
    --product Linux/Данные-КМВ/cmb11b_cl_dc000_l2708_20261217.npz \
    --json <out.json>
По умолчанию пути берутся относительно корня репозитория.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

A_S = 2.1e-9
NS = 0.965
K0 = 0.05
PREF = (16.0 * np.pi / 9.0) * A_S


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def info(path: Path) -> dict:
    return {"path": str(path), "size": int(path.stat().st_size),
            "sha256": sha256_file(path), "md5": md5_file(path)}


def integrate_ph(ks_pp: np.ndarray, PH_pp: np.ndarray,
                 exclude: list[int]) -> np.ndarray:
    keep = np.ones(len(ks_pp), dtype=bool)
    if exclude:
        keep[np.asarray(exclude, dtype=int)] = False
    kept = np.flatnonzero(keep)
    runs = np.split(kept, np.flatnonzero(np.diff(kept) > 1) + 1)
    base = (ks_pp / K0)[:, None] ** (NS - 1.0)
    return PREF * sum(
        np.trapezoid((PH_pp ** 2 * base)[r], x=np.log(ks_pp[r]), axis=0)
        for r in runs)


def p1_metrics(our: np.ndarray, ref_pp_by_L: np.ndarray) -> dict:
    L = np.arange(2, 2501)
    o = np.asarray(our, float)[L - 2]
    r = np.asarray(ref_pp_by_L, float)[L]
    bad = ~(np.isfinite(o) & np.isfinite(r) & (r > 0))
    if np.any(bad):
        raise RuntimeError(f"неположительный/нечисловой эталон в {int(bad.sum())} точках")
    ratio = o / r
    dev = ratio - 1.0
    bands = [(2, 50, False, 0.005)]
    for lo in range(50, 1950, 50):
        bands.append((lo, lo + 50, False, 0.005))
    bands.append((1950, 2000, True, 0.005))
    bands.append((2001, 2050, False, 0.010))
    for lo in range(2050, 2450, 50):
        bands.append((lo, lo + 50, False, 0.010))
    bands.append((2450, 2500, True, 0.010))
    rows = []
    for lo, hi, inc, thr in bands:
        m = (L >= lo) & (L <= hi if inc else L < hi)
        br = float(np.sum(o[m]) / np.sum(r[m]))
        bd = float(br - 1.0)
        rows.append({
            "lo": lo, "hi": hi, "inclusive": bool(inc),
            "domain": "D1" if hi <= 2000 else "D2",
            "sum_ours": float(np.sum(o[m])),
            "sum_ref": float(np.sum(r[m])),
            "ratio": br, "dev_pct": 100.0 * bd,
            "threshold_pct": 100.0 * thr,
            "pass": bool(abs(bd) <= thr),
            "mean_point_ratio_dev_pct": float(100.0 * np.mean(ratio[m] - 1.0)),
            "max_abs_point_dev_pct": float(100.0 * np.max(np.abs(ratio[m] - 1.0))),
        })
    d1 = [abs(x["dev_pct"]) / 100 for x in rows if x["domain"] == "D1"]
    d2 = [abs(x["dev_pct"]) / 100 for x in rows if x["domain"] == "D2"]
    low_pt = float(np.max(np.abs(dev[L <= 2000])))
    high_pt = float(np.max(np.abs(dev[L >= 2001])))
    pt_global_max = float(np.max(np.abs(dev)))
    l_at_global_max = int(L[int(np.argmax(np.abs(dev)))])
    sign = 0
    changes = []
    for idx, x in enumerate(dev):
        if x == 0 or not np.isfinite(x) or abs(x) <= 1e-5:
            continue
        s = 1 if x > 0 else -1
        if sign and s != sign:
            changes.append(int(L[idx]))
        sign = s
    ratio_2500 = float(ratio[L == 2500][0])
    fail_rows = [x for x in rows if not x["pass"]]
    numeric_pass = bool(
        max(d1) <= 0.005 and low_pt <= 0.010 and
        max(d2) <= 0.010 and high_pt <= 0.015 and
        0.99 <= ratio_2500 <= 1.005 and
        not fail_rows)
    details = {}
    for ell in (2, 3, 5, 10, 30, 50, 100, 150, 300, 500, 1000, 1500, 2000, 2500):
        if ell <= 2500:
            details[str(ell)] = {
                "ours": float(our[ell - 2]),
                "ref": float(ref_pp_by_L[ell]),
                "ratio": float(our[ell - 2] / ref_pp_by_L[ell]),
                "dev_pct": float(100.0 * (our[ell - 2] / ref_pp_by_L[ell] - 1.0)),
            }
    return {
        "domain1_band_max_pct": 100.0 * max(d1),
        "domain2_band_max_pct": 100.0 * max(d2),
        "point_max_low_pct": 100.0 * low_pt,
        "point_max_high_pct": 100.0 * high_pt,
        "point_max_global_pct": 100.0 * pt_global_max,
        "L_at_point_max_global": l_at_global_max,
        "ratio_L2500": ratio_2500,
        "R2500_ok": bool(0.99 <= ratio_2500 <= 1.005),
        "sign_changes_gt_1e-5": len(changes),
        "sign_change_Ls": changes,
        "bands_failed": len(fail_rows),
        "failed_bands": [f"[{x['lo']},{x['hi']}{']' if x['inclusive'] else ')'}" for x in fail_rows],
        "numeric_pass": numeric_pass,
        "selected_L": details,
        "bands": rows,
    }


def selected_k_ratios(ks, PH, transfer_path: Path, ref_path: Path,
                      indices, Ls_list) -> list[dict]:
    d = np.load(transfer_path, allow_pickle=True)
    qs, Ls, T = d["q"], d["Ls"], d["T"]
    lq = np.log(qs)
    out = []
    for i in indices:
        k = float(ks[i])
        lk = np.log(k)
        rec = {"idx": int(i), "k": k, "rows": []}
        for L in Ls_list:
            j = np.where(Ls == L)[0]
            if len(j) == 0:
                continue
            refv = float(-1.5 * np.interp(lk, lq, T[2, j[0], :]))
            our = float(PH[i, L - 2])
            rec["rows"].append({
                "L": int(L), "our": our, "ref": refv,
                "ratio": (our / refv) if refv != 0 else None,
            })
        out.append(rec)
    return out


def main() -> int:
    root = Path(__file__).resolve().parents[5]
    ap = argparse.ArgumentParser()
    ap.add_argument("--block-checkpoint",
                    default=str(root / "Linux/Данные-КМВ/cmb11b_checkpoint_dc000_l2708_20261217.npz"))
    ap.add_argument("--product",
                    default=str(root / "Linux/Данные-КМВ/cmb11b_cl_dc000_l2708_20261217.npz"))
    ap.add_argument("--ref",
                    default=str(root / "Linux/Данные-КМВ/camb_linear_ref_dc000_l2508_20261217.npz"))
    ap.add_argument("--transfer",
                    default=str(root / "Linux/Расчётные-машины/Оптимизация/диагностика_20261212/p1_разбор_20261217/dc0_camb_cs2_1.npz"))
    ap.add_argument("--grid",
                    default=str(root / "Linux/Расчётные-машины/Оптимизация/grid_step1_khybrid_lowk_k03_2267.npy"))
    ap.add_argument("--tail-grid",
                    default=str(root / "Linux/Расчётные-машины/Оптимизация/grid_step1_planck_tail_k03_k26_dln003.npy"))
    ap.add_argument("--bg",
                    default=str(root / "Linux/Данные-КМВ/cmb_bg_family_m09_dc000_ai1e8.npz"))
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    paths = {k: Path(v) for k, v in {
        "block_checkpoint": args.block_checkpoint,
        "product": args.product,
        "ref": args.ref,
        "transfer": args.transfer,
        "grid": args.grid,
        "tail_grid": args.tail_grid,
        "bg": args.bg}.items()}

    started = datetime.now(timezone.utc)
    ks_grid = np.load(paths["grid"])
    tgrid = np.load(paths["tail_grid"])
    bg_sha = sha256_file(paths["bg"])
    grid_sha = sha256_file(paths["grid"])
    tail_grid_sha = sha256_file(paths["tail_grid"])

    ck = np.load(paths["block_checkpoint"], allow_pickle=True)
    prod = np.load(paths["product"], allow_pickle=True)
    ref = np.load(paths["ref"], allow_pickle=True)
    nk = len(ks_grid)
    lmax = 2708
    health = {
        "block_checkpoint": info(paths["block_checkpoint"]),
        "product": info(paths["product"]),
        "ref": info(paths["ref"]),
        "transfer": info(paths["transfer"]),
        "grid": info(paths["grid"]),
        "tail_grid": info(paths["tail_grid"]),
        "bg": info(paths["bg"]),
        "block_keys": ck.files,
        "product_keys": prod.files,
    }
    problems = []
    for key in ("ks", "TH", "EH", "PH", "done"):
        if key not in ck.files:
            problems.append(f"checkpoint missing {key}")
    if not problems:
        if ck["ks"].shape != (nk,) or ck["TH"].shape != (nk, lmax - 1) \
                or ck["EH"].shape != (nk, lmax - 1) or ck["PH"].shape != (nk, lmax - 1):
            problems.append("block checkpoint shape mismatch")
        if not np.all(ck["done"].astype(bool)):
            problems.append(f"block done {int(ck['done'].sum())}/{nk}")
        for key in ("TH", "EH", "PH"):
            if not np.all(np.isfinite(ck[key])):
                problems.append(f"block {key} non-finite")
            zero_rows = np.flatnonzero(np.all(ck[key] == 0, axis=1))
            if len(zero_rows):
                problems.append(f"block {key} zero rows {zero_rows.tolist()[:10]}")
        if "nfev_full" in ck.files:
            nfev = ck["nfev_tc"].astype(int) + ck["nfev_full"].astype(int)
            if np.any(nfev <= 0):
                problems.append(f"block nfev<=0 rows {np.flatnonzero(nfev <= 0).tolist()[:10]}")
            health["block_nfev"] = {
                "median": float(np.median(nfev)),
                "max": int(nfev.max()),
                "min": int(nfev.min()),
                "nfev_tc_sum": int(ck["nfev_tc"].sum()),
                "nfev_full_sum": int(ck["nfev_full"].sum()),
            }
        health["block_done"] = int(np.count_nonzero(ck["done"]))
        health["block_meta"] = {
            "tag": str(ck["tag"].item()) if "tag" in ck.files else None,
            "lmax": int(ck["lmax"].item()) if "lmax" in ck.files else None,
            "n_uniform": int(ck["n_uniform"].item()) if "n_uniform" in ck.files else None,
            "solver": str(ck["solver"].item()) if "solver" in ck.files else None,
            "bg_sha256": str(ck["bg_sha256"].item()) if "bg_sha256" in ck.files else None,
            "grid_sha256": str(ck["grid_sha256"].item()) if "grid_sha256" in ck.files else None,
        }
        if "bg_sha256" in ck.files and str(ck["bg_sha256"].item()) != bg_sha:
            problems.append("checkpoint bg_sha256 mismatch")
        if "grid_sha256" in ck.files and str(ck["grid_sha256"].item()) != grid_sha:
            problems.append("checkpoint grid_sha256 mismatch")

    # Product checks and P1
    for key in ("ks", "PH", "Cl_PP_dimless", "PH_tail", "ks_tail", "ls", "ls_lensed"):
        if key not in prod.files:
            problems.append(f"product missing {key}")
    if not problems:
        PH = np.asarray(prod["PH"], float)
        PH_tail = np.asarray(prod["PH_tail"], float)
        ks = np.asarray(prod["ks"], float)
        ks_tail = np.asarray(prod["ks_tail"], float)
        Cl_PP = np.asarray(prod["Cl_PP_dimless"], float)
        if ks.shape != (nk,) or not np.allclose(ks, ks_grid):
            problems.append("product ks mismatch")
        if PH.shape != (nk, lmax - 1):
            problems.append(f"product PH shape {PH.shape}")
        if ks_tail.shape != (len(tgrid),) or not np.allclose(ks_tail, tgrid):
            problems.append("product ks_tail mismatch")
        if PH_tail.shape != (len(tgrid), lmax - 1):
            problems.append(f"product PH_tail shape {PH_tail.shape}")
        for name, arr in (("PH", PH), ("PH_tail", PH_tail)):
            if not np.all(np.isfinite(arr)):
                problems.append(f"{name} non-finite")
            zr = np.flatnonzero(np.all(arr == 0, axis=1))
            if len(zr):
                problems.append(f"{name} zero rows {zr.tolist()[:10]}")
        if np.array_equal(PH, ck["PH"]) is False:
            problems.append("product PH != checkpoint PH")
        for key, expected in (("lmax", lmax), ("lmax_lensed", 2508), ("nk", nk)):
            if key in prod.files and int(prod[key].item()) != expected:
                problems.append(f"product {key}={prod[key].item()} != {expected}")
        if "bg_sha256" in prod.files and str(prod["bg_sha256"].item()) != bg_sha:
            problems.append("product bg_sha256 mismatch")
        if "grid_sha256" in prod.files and str(prod["grid_sha256"].item()) != grid_sha:
            problems.append("product grid_sha256 mismatch")
        if "excluded" in prod.files and len(prod["excluded"]):
            problems.append(f"product excluded={prod['excluded'].tolist()}")
        if not np.all(np.isfinite(Cl_PP)):
            problems.append("product Cl_PP non-finite")
        if len(Cl_PP) != lmax - 1:
            problems.append(f"product Cl_PP length {len(Cl_PP)}")
        health["product_meta"] = {
            "lmax": int(prod["lmax"].item()) if "lmax" in prod.files else None,
            "lmax_lensed": int(prod["lmax_lensed"].item()) if "lmax_lensed" in prod.files else None,
            "nk": int(prod["nk"].item()) if "nk" in prod.files else None,
            "solver": str(prod["solver"].item()) if "solver" in prod.files else None,
            "n_uniform": int(prod["n_uniform"].item()) if "n_uniform" in prod.files else None,
            "tail_tag": str(prod["tail_tag"].item()) if "tail_tag" in prod.files else None,
            "tail_sha256": str(prod["tail_sha256"].item()) if "tail_sha256" in prod.files else None,
            "bg_sha256": str(prod["bg_sha256"].item()) if "bg_sha256" in prod.files else None,
            "grid_sha256": str(prod["grid_sha256"].item()) if "grid_sha256" in prod.files else None,
            "excluded": prod["excluded"].tolist() if "excluded" in prod.files else None,
        }
        pk_pp = np.concatenate([ks, ks_tail])
        php = np.vstack([PH, PH_tail])
        rec_full = integrate_ph(pk_pp, php, [])
        rel_formula = float(np.max(np.abs(rec_full / Cl_PP - 1.0)))
        health["formula_rel_diff"] = rel_formula
        if rel_formula > 1e-10:
            problems.append(f"Cl_PP formula mismatch {rel_formula}")
        ref_pp = np.asarray(ref["Cl_camb_PP_linear_dc000"], float)
        m_full = p1_metrics(Cl_PP, ref_pp)
        rec_excl = integrate_ph(pk_pp, php, [87, 88, 89])
        m_excl = p1_metrics(rec_excl, ref_pp)
        health["p1_full"] = m_full
        health["p1_excl_87_88_89"] = m_excl
        health["selected_k_ratios"] = selected_k_ratios(
            ks, PH, paths["transfer"], paths["ref"],
            [0, 40, 80, 87, 88, 89, 100, 200, 400, 700, 1000, 1133, 1500, 2000, 2266],
            [2, 3, 5, 10, 30, 50, 100, 150, 300, 500, 1000, 1500, 2000, 2500])
        # diagnostics: lensed Cl vs clean CAMB reference (not P1 verdict)
        diag_lens = {}
        for name, key_prod, key_ref in (
                ("TT", "Cl_TT_lens_uK2", "Cl_camb_TT_lens_uK2_linear_dc000"),
                ("EE", "Cl_EE_lens_uK2", "Cl_camb_EE_lens_uK2_linear_dc000"),
                ("TE", "Cl_TE_lens_uK2", "Cl_camb_TE_lens_uK2_linear_dc000")):
            if key_prod in prod.files and key_ref in ref.files:
                a = np.asarray(prod[key_prod], float)
                b = np.asarray(ref[key_ref], float)[2:2 + len(a)]
                sel = np.arange(2, 2 + len(a))
                # relative difference at l>=30 normalized by max |ref| for TE zeros
                m = sel >= 30
                denom = np.max(np.abs(b[m]))
                diag_lens[name] = {
                    "n": int(len(a)),
                    "lmax": int(sel[-1]),
                    "max_abs_diff_over_max_ref_30plus_pct": float(100.0 * np.max(np.abs(a[m] - b[m])) / denom),
                    "max_rel_30_1000_pct": float(100.0 * np.max(np.abs(a[m & (sel <= 1000)] / b[m & (sel <= 1000)] - 1.0))),
                }
        health["lensed_vs_new_camb_diag"] = diag_lens

    health["problems"] = problems
    health["created_utc"] = datetime.now(timezone.utc).isoformat()
    health["started_utc"] = started.isoformat()
    text = json.dumps(health, ensure_ascii=False, indent=2) + "\n"
    if args.json:
        Path(args.json).write_text(text)
    print(f"created_utc {health['created_utc']}")
    print(f"problems {len(problems)}: {problems[:10]}")
    print("block_done", health.get("block_done"), "nfev", health.get("block_nfev"))
    print("formula_rel_diff", health.get("formula_rel_diff"))
    for label in ("p1_full", "p1_excl_87_88_89"):
        m = health.get(label)
        if not m:
            continue
        print(f"{label}: pass={m['numeric_pass']} D1_band_max={m['domain1_band_max_pct']:.6f}% "
              f"D2_band_max={m['domain2_band_max_pct']:.6f}% "
              f"pt_low={m['point_max_low_pct']:.6f}% pt_high={m['point_max_high_pct']:.6f}% "
              f"global_pt={m['point_max_global_pct']:.6f}% at L={m['L_at_point_max_global']} "
              f"R2500={m['ratio_L2500']:.8f} ok={m['R2500_ok']} "
              f"sign_changes={m['sign_changes_gt_1e-5']} failed_bands={m['bands_failed']} "
              f"{m['failed_bands'][:8]}")
        for ell in ("2", "3", "5", "10", "50", "100", "500", "1000", "2000", "2500"):
            x = m["selected_L"][ell]
            print(f"  L={ell:>4} ours={x['ours']:.8e} ref={x['ref']:.8e} "
                  f"ratio={x['ratio']:.8f} dev={x['dev_pct']:+.5f}%")
    if health.get("lensed_vs_new_camb_diag"):
        print("lensed_vs_new_camb_diag", json.dumps(health["lensed_vs_new_camb_diag"], ensure_ascii=False))
    if health.get("selected_k_ratios"):
        print("selected_k_ratios (where ref!=0):")
        for rec in health["selected_k_ratios"]:
            vals = [f"L{r['L']}:{r['ratio']:+.6f}" for r in rec["rows"] if r["ratio"] is not None]
            print(f"  idx={rec['idx']:4d} k={rec['k']:.8e} " + " ".join(vals))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
