"""Фиксированный 20-точечный тест сходимости численных режимов 11b (семья).

Правило выбора режима заморожено 15.12.2026 16:00 UTC
(Отчёты-расчётов/диагностика_точность_ODE_20261215.md, §4):
критерий приёмки — сходимость TH/EH <= 1e-8 (общие столбцы l=2..2508),
PH <= 5e-4; набор индексов фиксирован до прогона; выбирается самый
слабый сошедшийся режим.

Скрипт делает ровно одну точку (и, если шард получает вторую, ещё одну)
для одного названного режима.  Тяжёлые прогоны — только GitHub Actions;
локально запускаются лишь разрешённые лёгкие проверки.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
import threading
import time
import traceback
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cmb11b as M  # noqa: E402

FIXED_INDICES = (0, 5, 21, 37, 53, 69, 85, 86, 90, 101,
                 117, 133, 149, 165, 181, 197, 213, 500, 1000, 2266)
LMAX_TEST = 2508
N_UNIFORM = 10000
BG_TAG = "family_m09_dc006_ai1e8"
GRID_FILE = "grid_step1_khybrid_lowk_k03_2267.npy"

MODES = {
    # Опорный тугой режим и два независимых контроля сходимости.
    "ref_bdf": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                    full_method="BDF", full_rtol=1e-12, full_atol=1e-15),
    "ref_radau": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                      full_method="Radau", full_rtol=1e-8, full_atol=1e-17),
    "ref_tc_radau": dict(tc_method="Radau", rtol1=1e-12, atol1=1e-18,
                         full_method="BDF", full_rtol=1e-12,
                         full_atol=1e-15),
    # Кандидаты от слабых к более дорогим (полная стадия Radau).
    "cand_R_tc1e10_a15": dict(tc_method="DOP853", rtol1=1e-10,
                              atol1=1e-14, full_method="Radau",
                              full_rtol=1e-8, full_atol=1e-15),
    "cand_R_tc1e10_a17": dict(tc_method="DOP853", rtol1=1e-10,
                              atol1=1e-14, full_method="Radau",
                              full_rtol=1e-8, full_atol=1e-17),
    "cand_R_tc1e12_a15": dict(tc_method="DOP853", rtol1=1e-12,
                              atol1=1e-18, full_method="Radau",
                              full_rtol=1e-8, full_atol=1e-15),
    # Кандидаты от слабых к более дорогим (полная стадия BDF).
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
    # Третий раунд (15.12.2026): сертификация разреженного якобиана
    # (sparse=True) и проверка сходимости более тугих BDF.
    "cand_R9_sp": dict(tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
                       full_method="Radau", full_rtol=1e-9, full_atol=1e-17,
                       sparse=True),
    "cand_R9_tc1e11_sp": dict(tc_method="DOP853", rtol1=1e-11,
                              atol1=1e-16, full_method="Radau",
                              full_rtol=1e-9, full_atol=1e-17,
                              sparse=True),
    "cand_B3_tc1e12_a16": dict(tc_method="DOP853", rtol1=1e-12,
                               atol1=1e-18, full_method="BDF",
                               full_rtol=1e-13, full_atol=1e-16),
    "cand_B3_tc1e12_a16_sp": dict(tc_method="DOP853", rtol1=1e-12,
                                  atol1=1e-18, full_method="BDF",
                                  full_rtol=1e-13, full_atol=1e-16,
                                  sparse=True),
    "cand_B4_tc1e12_a17_sp": dict(tc_method="DOP853", rtol1=1e-12,
                                  atol1=1e-18, full_method="BDF",
                                  full_rtol=1e-14, full_atol=1e-17,
                                  sparse=True),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def atomic_save(path: Path, **arrays):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("wb") as stream:
        np.savez(stream, **arrays)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(tmp, path)


def run_point(i: int, k_mpc: float, b, N, mode_name: str, mode: dict,
              bg_sha: str, grid_sha: str, cmb_sha: str,
              out_dir: Path) -> bool:
    k = float(k_mpc) / M.h0()
    out_path = out_dir / f"numtest_{mode_name}_i{i:04d}.npz"
    print(f"[{time.strftime('%H:%M:%S')}] START mode={mode_name} "
          f"index={i} k_mpc={k_mpc:.12g} cfg={mode}", flush=True)
    stop = threading.Event()
    t0 = time.time()

    def pulse():
        while not stop.wait(120.0):
            print(f"[{time.strftime('%H:%M:%S')}] pulse mode={mode_name} "
                  f"index={i} elapsed={time.time()-t0:.1f}s", flush=True)

    thd = threading.Thread(target=pulse, daemon=True)
    thd.start()
    stats = {}
    mode = dict(mode)
    sparse = bool(mode.pop("sparse", False))
    jac = M.jac_pattern(M.LMAX, 3) if sparse else None
    try:
        Y = M.solve_k_fam(k, b, N, stats=stats, jac_sparsity=jac,
                          **mode)
        src = M.source_grid_fam(k, Y, b, N)
        th = np.asarray(M.theta_l_uniform(
            src, LMAX_TEST, k, n_uniform=N_UNIFORM), dtype=np.float64)
        eh = np.asarray(M.E_l_uniform(
            src, LMAX_TEST, k, n_uniform=N_UNIFORM), dtype=np.float64)
        ph = np.asarray(M.weyl_l_uniform(
            src, LMAX_TEST, k, n_uniform=N_UNIFORM), dtype=np.float64)
        dt = time.time() - t0
        atomic_save(
            out_path, status=np.array("ok"), mode=np.array(mode_name),
            index=np.array(i), k_mpc=np.array(k_mpc),
            k_h0=np.array(k), lmax=np.array(LMAX_TEST),
            n_uniform=np.array(N_UNIFORM), sparse=np.array(sparse),
            th=th, eh=eh, ph=ph,
            nfev_tc=np.array(stats.get("nfev_tc", -1), dtype=np.int64),
            nfev_full=np.array(stats.get("nfev_full", -1),
                               dtype=np.int64),
            seconds=np.array(dt),
            tc_method=np.array(mode["tc_method"]),
            rtol1=np.array(mode["rtol1"]), atol1=np.array(mode["atol1"]),
            full_method=np.array(mode["full_method"]),
            full_rtol=np.array(mode["full_rtol"]),
            full_atol=np.array(mode["full_atol"]),
            bg_sha256=np.array(bg_sha),
            grid_sha256=np.array(grid_sha),
            cmb_sha256=np.array(cmb_sha),
        )
        print(f"[{time.strftime('%H:%M:%S')}] DONE mode={mode_name} "
              f"index={i} seconds={dt:.2f} "
              f"nfev={stats.get('nfev_tc')}/{stats.get('nfev_full')} "
              f"TH2={th[0]!r} EH2={eh[0]!r} PH2={ph[0]!r} "
              f"file={out_path.name}", flush=True)
        return True
    except Exception as exc:
        dt = time.time() - t0
        msg = f"{type(exc).__name__}: {exc}"
        trace = traceback.format_exc()
        atomic_save(
            out_path, status=np.array("error"), mode=np.array(mode_name),
            index=np.array(i), k_mpc=np.array(k_mpc), k_h0=np.array(k),
            lmax=np.array(LMAX_TEST), n_uniform=np.array(N_UNIFORM),
            error=np.array(msg), traceback_text=np.array(trace),
            seconds=np.array(dt),
            nfev_tc=np.array(stats.get("nfev_tc", -1), dtype=np.int64),
            nfev_full=np.array(stats.get("nfev_full", -1),
                               dtype=np.int64),
            tc_method=np.array(mode["tc_method"]),
            rtol1=np.array(mode["rtol1"]), atol1=np.array(mode["atol1"]),
            full_method=np.array(mode["full_method"]),
            full_rtol=np.array(mode["full_rtol"]),
            full_atol=np.array(mode["full_atol"]),
            bg_sha256=np.array(bg_sha),
            grid_sha256=np.array(grid_sha),
            cmb_sha256=np.array(cmb_sha),
        )
        print(f"[{time.strftime('%H:%M:%S')}] ERROR mode={mode_name} "
              f"index={i} seconds={dt:.2f} {msg}\n{trace}", flush=True)
        return False
    finally:
        stop.set()
        thd.join(timeout=1.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=sorted(MODES))
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--nshards", type=int, default=16)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    if not (0 <= args.shard < args.nshards):
        ap.error("require 0 <= shard < nshards")
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    os.environ.setdefault("MKL_NUM_THREADS", "1")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    bg_path = Path(M.RUN) / f"cmb_bg_{BG_TAG}.npz"
    grid_path = HERE / GRID_FILE
    b = M.Bg(str(bg_path))
    M.set_h0(M.bg_h(b))
    M.A_START = 1e-6
    M.A_TC = 1.0 / 20001.0
    N = M.make_grid()
    ks = np.load(grid_path)
    bg_sha = sha256_file(bg_path)
    grid_sha = sha256_file(grid_path)
    cmb_sha = sha256_file(Path(M.__file__).resolve())
    points = [(FIXED_INDICES[j], float(ks[FIXED_INDICES[j]]))
              for j in range(len(FIXED_INDICES))
              if j % args.nshards == args.shard]
    print(f"fixed20 mode={args.mode} shard={args.shard}/{args.nshards} "
          f"points={[p[0] for p in points]} bg={bg_path} "
          f"bg_sha={bg_sha[:16]} grid_sha={grid_sha[:16]} "
          f"cmb_sha={cmb_sha[:16]}", flush=True)
    ok = True
    for i, k_mpc in points:
        ok = run_point(i, k_mpc, b, N, args.mode, MODES[args.mode],
                       bg_sha, grid_sha, cmb_sha, out_dir) and ok
    print(f"shard finished mode={args.mode} shard={args.shard} ok={ok}",
          flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
