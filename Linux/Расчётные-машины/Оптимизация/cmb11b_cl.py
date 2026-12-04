"""Parallel, resumable TT calculation for 11b stage 1.

Run from the phone's Linux folder:
    /tmp/opencode/venv/bin/python cmb11b_cl.py --nk 32 --lmax 1500

Each completed k is atomically checkpointed and synchronized to the phone.
"""
from __future__ import annotations

import argparse
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from concurrent.futures.process import BrokenProcessPool
from datetime import datetime
import json
import os
import subprocess
import time
import traceback
from pathlib import Path

import numpy as np

import cmb11b as M

A_S = 2.1e-9
NS = 0.965
K0 = 0.05
T_CMB_UK = 2.7255e6
PHONE_DATA = "Linux/Данные-КМВ"
PHONE_LOGS = "Linux/Чекпоинт"
_WORKER_BG = None
_WORKER_N = None


def atomic_save(path: Path, **arrays):
    temp = path.with_name(path.name + ".tmp")
    with temp.open("wb") as stream:
        np.savez(stream, **arrays)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temp, path)


def sync_to_phone(path: Path):
    try:
        subprocess.run(
            ["omalauncher", "put", str(path), PHONE_DATA],
            check=True,
            stdout=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, OSError) as exc:
        print(f"WARNING: local checkpoint saved, phone sync failed: {exc}",
              flush=True)


def append_run_log(path: Path, message: str, *, exc=None, sync=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        if path.stat().st_size == 0:
            stream.write("# Журнал расчёта CMB 11b\n\n")
        timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
        stream.write(f"## {timestamp}\n\n{message}\n\n")
        if exc is not None:
            trace = "".join(traceback.format_exception(
                type(exc), exc, exc.__traceback__))
            stream.write("**Traceback:**\n\n```text\n")
            stream.write(trace)
            if not trace.endswith("\n"):
                stream.write("\n")
            stream.write("```\n\n")
        stream.flush()
        os.fsync(stream.fileno())
    if sync:
        try:
            subprocess.run(
                ["omalauncher", "put", str(path), PHONE_LOGS],
                check=True,
                stdout=subprocess.DEVNULL,
                timeout=30,
            )
        except (subprocess.CalledProcessError, OSError,
                subprocess.TimeoutExpired) as sync_exc:
            print(f"WARNING: run log saved locally, phone sync failed: "
                  f"{sync_exc}", flush=True)


def restore_checkpoint(path: Path):
    listing = subprocess.run(
        ["omalauncher", "ls", PHONE_DATA],
        check=True,
        capture_output=True,
        text=True,
    )
    files = json.loads(listing.stdout)
    if any(entry["name"] == path.name and not entry["dir"] for entry in files):
        subprocess.run(
            ["omalauncher", "get", f"{PHONE_DATA}/{path.name}",
             str(path.parent)],
            check=True,
            stdout=subprocess.DEVNULL,
        )


def load_checkpoint(path, ks, lmax, tag):
    TH = np.zeros((len(ks), lmax - 1), dtype=np.float64)
    done = np.zeros(len(ks), dtype=bool)
    if not path.exists():
        return TH, done

    with np.load(path) as saved:
        if (str(saved["tag"].item()) != tag
                or int(saved["lmax"]) != lmax
                or not np.array_equal(saved["ks"], ks)
                or saved["TH"].shape != TH.shape):
            raise ValueError(
                f"Checkpoint {path} does not match this run; "
                "preserve it and choose a new --tag."
            )
        TH[:] = saved["TH"]
        done[:] = saved["done"]
    return TH, done


def save_checkpoint(path, ks, TH, done, lmax, tag):
    atomic_save(path, ks=ks, TH=TH, done=done, lmax=np.array(lmax),
                tag=np.array(tag))
    sync_to_phone(path)


def initialize_worker(bg_tag, N):
    global _WORKER_BG, _WORKER_N
    _WORKER_BG = M.Bg(str(Path(M.RUN) / f"cmb_bg_{bg_tag}.npz"))
    _WORKER_N = N


def compute_one(item):
    i, k_mpc, lmax = item
    start = time.monotonic()
    k = k_mpc / M.H0_MPC
    states = M.solve_k(k, _WORKER_BG, _WORKER_N)
    source = M.source_grid(k, states, _WORKER_BG, _WORKER_N)
    theta = M.theta_l(source, lmax, k)
    return i, theta, time.monotonic() - start


def camb_cl(lmax):
    import camb
    p = camb.CAMBparams()
    p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200,
                    omk=0.0, tau=0.054, mnu=0.0,
                    num_massive_neutrinos=0)
    p.set_for_lmax(lmax, lens_potential_accuracy=0)
    p.DoLensing = False
    p.set_accuracy(AccuracyBoost=2.0)
    from camb.initialpower import InitialPowerLaw
    p.InitPower = InitialPowerLaw(As=A_S, ns=NS, pivot_scalar=K0)
    res = camb.get_results(p)
    cls = res.get_cmb_power_spectra(
        p, CMB_unit="muK", raw_cl=True)["unlensed_scalar"][:, 0]
    return cls[2:lmax + 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nk", type=int, default=32)
    ap.add_argument("--lmax", type=int, default=1500)
    ap.add_argument("--tag", default="stage1_planck")
    ap.add_argument("--bg-tag", default=None,
                    help="background tag (defaults to --tag)")
    ap.add_argument("--kmin", type=float, default=1e-5)
    ap.add_argument("--kmax", type=float, default=0.3)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--only-index", type=int,
                    help="compute only this zero-based k-grid index (0 is kmin)")
    ap.add_argument("--no-sync", action="store_true",
                    help="keep checkpoints local instead of uploading each one")
    args = ap.parse_args()
    if (args.nk < 2 or args.lmax < 2 or args.workers < 1
            or not (0 < args.kmin < args.kmax)):
        ap.error("require nk>=2, lmax>=2, workers>=1, and 0<kmin<kmax")
    if args.only_index is not None and not 0 <= args.only_index < args.nk:
        ap.error("--only-index must be within the k grid")

    ks = np.geomspace(args.kmin, args.kmax, args.nk)
    bg_tag = args.bg_tag or args.tag
    checkpoint = Path(M.RUN) / f"cmb11b_checkpoint_{args.tag}.npz"
    final = Path(M.RUN) / f"cmb11b_cl_{args.tag}.npz"
    report_id = datetime.now().astimezone().strftime("%Y%m%dT%H%M%S")
    report_path = (Path(M.RUN).parent / "Чекпоинт"
                   / f"cmb11b_run_{args.tag}_{report_id}.md")
    append_run_log(
        report_path,
        f"Запуск: tag={args.tag}; nk={args.nk}; lmax={args.lmax}; "
        f"bg_tag={bg_tag}; workers={args.workers}; "
        f"only_index={args.only_index}; "
        f"checkpoint={checkpoint}.",
    )
    try:
        if not args.no_sync and not checkpoint.exists():
            restore_checkpoint(checkpoint)
        TH, done = load_checkpoint(checkpoint, ks, args.lmax, args.tag)
    except Exception as exc:
        append_run_log(report_path, "Ошибка при восстановлении или чтении checkpoint.",
                       exc=exc)
        raise
    N = M.make_grid()
    start = time.monotonic()
    remaining = int(np.count_nonzero(~done))
    if args.only_index is None:
        pending_indices = [i for i in range(len(ks)) if not done[i]]
    else:
        pending_indices = ([args.only_index]
                           if not done[args.only_index] else [])
    print(f"TT start: {remaining}/{args.nk} k remain; "
          f"{args.workers} workers; checkpoint={checkpoint}; "
          f"requested indices={pending_indices}", flush=True)
    append_run_log(
        report_path,
        f"Checkpoint загружен: завершённые индексы="
        f"{np.flatnonzero(done).tolist()}; ожидают индексы={pending_indices}; "
        f"k_mpc_inv={[float(ks[i]) for i in pending_indices]}.",
    )
    pending = [(i, float(ks[i]), args.lmax) for i in pending_indices]
    workers = args.workers
    last_heartbeat = time.monotonic()
    while pending:
        try:
            with ProcessPoolExecutor(
                    max_workers=workers,
                    initializer=initialize_worker,
                    initargs=(bg_tag, N)) as pool:
                futures = {pool.submit(compute_one, item): item
                           for item in pending}
                unfinished = set(futures)
                while unfinished:
                    completed, unfinished = wait(
                        unfinished, timeout=60, return_when=FIRST_COMPLETED)
                    if not completed:
                        if time.monotonic() - last_heartbeat >= 300:
                            append_run_log(
                                report_path,
                                f"Расчёт продолжается; прошло "
                                f"{time.monotonic()-start:.1f} с; "
                                f"ожидают индексы="
                                f"{[futures[f][0] for f in unfinished]}.",
                            )
                            last_heartbeat = time.monotonic()
                        continue
                    for future in completed:
                        i, theta, elapsed = future.result()
                        TH[i] = theta
                        done[i] = True
                        pending = [item for item in pending if item[0] != i]
                        if not args.no_sync:
                            save_checkpoint(checkpoint, ks, TH, done,
                                            args.lmax, args.tag)
                        else:
                            atomic_save(checkpoint, ks=ks, TH=TH, done=done,
                                        lmax=np.array(args.lmax),
                                        tag=np.array(args.tag))
                        message = (f"Точка завершена: индекс={i}; "
                                   f"k_mpc_inv={ks[i]:.12g}; "
                                   f"время расчёта={elapsed:.1f} с; "
                                   f"завершённые индексы="
                                   f"{np.flatnonzero(done).tolist()}.")
                        append_run_log(report_path, message)
                        print(f"k {i + 1}/{args.nk} ({ks[i]:.6g} Mpc^-1) "
                              f"done in {elapsed:.1f}s; "
                              f"{np.count_nonzero(~done)} remain; "
                              f"elapsed {time.monotonic()-start:.1f}s",
                              flush=True)
        except BrokenProcessPool as exc:
            append_run_log(
                report_path,
                f"Ошибка BrokenProcessPool; workers={workers}; "
                f"незавершённые индексы={[item[0] for item in pending]}; "
                f"checkpoint содержит индексы="
                f"{np.flatnonzero(done).tolist()}.",
                exc=exc,
            )
            if workers == 1:
                raise
            workers = 1
            pending = [item for item in pending if not done[item[0]]]
            print(f"WARNING: worker exited unexpectedly ({exc}); "
                  f"resuming {len(pending)} unfinished k with one worker",
                  flush=True)
        except Exception as exc:
            append_run_log(
                report_path,
                f"Ошибка расчёта; workers={workers}; "
                f"незавершённые индексы={[item[0] for item in pending]}; "
                f"checkpoint содержит индексы="
                f"{np.flatnonzero(done).tolist()}.",
                exc=exc,
            )
            raise

    if args.only_index is not None:
        append_run_log(
            report_path,
            f"Точечный прогон завершён: index={args.only_index}. "
            "Полный C_l намеренно не рассчитывался.",
        )
        print("Single k point complete; full C_l calculation skipped.",
              flush=True)
        return 0

    if not np.all(done):
        exc = RuntimeError("Not all k points are complete; refusing C_l output")
        append_run_log(report_path, "Неполная k-сетка; C_l не сохранялся.", exc=exc)
        raise exc

    integrand = TH**2 * (ks / K0)[:, None]**(NS - 1.0)
    Cl_dimless = (16.0 * np.pi / 9.0) * A_S * np.trapezoid(
        integrand, x=np.log(ks), axis=0)
    Cl_uK2 = Cl_dimless * T_CMB_UK**2
    Clc = camb_cl(args.lmax)
    ls = np.arange(2, args.lmax + 1)
    ratio = Cl_uK2 / Clc
    print("\n l      C_l own [uK^2]   C_l CAMB [uK^2]   ratio")
    for lo, hi in [(30, 800), (30, min(1500, args.lmax))]:
        sel = (ls >= lo) & (ls <= hi)
        if np.any(sel):
            print(f"max |ΔC_l/C_l|, {lo}≤l≤{hi}: "
                  f"{np.max(np.abs(ratio[sel]-1)):.4%}")
    for ell in [2, 5, 10, 20, 30, 50, 80, 100, 150, 200, 250, 300,
                400, 500, 600, 700, 800, 900, 1000, 1200, 1500]:
        if ell <= args.lmax:
            i = ell - 2
            print(f"{ell:5d} {Cl_uK2[i]:14.4e} {Clc[i]:14.4e} "
                  f"{ratio[i]:9.4f}")

    atomic_save(final, ks=ks, TH=TH, Cl_dimless=Cl_dimless,
                Cl_uK2=Cl_uK2, Cl_camb_uK2=Clc, ls=ls,
                nk=np.array(args.nk), lmax=np.array(args.lmax))
    if not args.no_sync:
        sync_to_phone(final)
    print(f"saved: {final}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
