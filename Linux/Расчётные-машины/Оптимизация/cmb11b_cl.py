"""Parallel, resumable TT calculation for 11b stage 1.

Run from the phone's Linux folder:
    python cmb11b_cl.py --grid-file <grid.npy> --tag <new-tag> \
        --bg-tag stage1_planck --solver LSODA --n-uniform 10000 \
        --ztc 20000 --sync-every 1

Each completed k is atomically checkpointed and synchronized to the phone.
Theta_l uses the uniform-chi projection validated in step 0
(theta_l_uniform in cmb11b.py), not the ODE-grid trapezoid.

The checkpoint stores solver, n_uniform and a_tc so that runs with different
physics or projection settings can never be resumed from each other.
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
from diag_total import bf_bg

A_S = 2.1e-9
NS = 0.965
K0 = 0.05
T_CMB_UK = 2.7255e6
PHONE_DATA = "Linux/Данные-КМВ"
PHONE_LOGS = "Linux/Чекпоинт"
DEFAULT_A_TC = 1.0 / 5000.0
_WORKER_BG = None
_WORKER_N = None
_WORKER_N_UNIFORM = None


def atomic_save(path: Path, **arrays):
    temp = path.with_name(path.name + ".tmp")
    with temp.open("wb") as stream:
        np.savez(stream, **arrays)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temp, path)


def sync_to_phone(path: Path):
    # The protocol mirrors every checkpoint .npz to both Данные-КМВ/ and
    # Чекпоинт/ under the same name (see canon 5.1/5.10).
    for folder in (PHONE_DATA, PHONE_LOGS):
        try:
            subprocess.run(
                ["omalauncher", "put", str(path), folder],
                check=True,
                stdout=subprocess.DEVNULL,
            )
        except (subprocess.CalledProcessError, OSError) as exc:
            print(f"WARNING: local checkpoint saved, phone sync to "
                  f"{folder} failed: {exc}", flush=True)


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


def load_checkpoint(path, ks, lmax, tag, *, solver, n_uniform):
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
        saved_solver = (str(saved["solver"].item())
                        if "solver" in saved.files else "LSODA")
        if saved_solver != solver:
            raise ValueError(
                f"Checkpoint {path} was made with solver={saved_solver}, "
                f"this run uses {solver}; choose a new --tag.")
        saved_n = (int(saved["n_uniform"])
                   if "n_uniform" in saved.files else 10000)
        if saved_n != n_uniform:
            raise ValueError(
                f"Checkpoint {path} was made with n_uniform={saved_n}, "
                f"this run uses {n_uniform}; choose a new --tag.")
        saved_a = (float(saved["a_tc"])
                   if "a_tc" in saved.files else DEFAULT_A_TC)
        if not np.isclose(saved_a, M.A_TC, rtol=0.0, atol=1e-18):
            raise ValueError(
                f"Checkpoint {path} was made with a_tc={saved_a!r}, "
                f"this run uses a_tc={M.A_TC!r} (different z_tc); "
                "choose a new --tag.")
        TH[:] = saved["TH"]
        done[:] = saved["done"]
    return TH, done


def save_checkpoint(path, ks, TH, done, lmax, tag, *, solver, n_uniform):
    atomic_save(path, ks=ks, TH=TH, done=done, lmax=np.array(lmax),
                tag=np.array(tag), solver=np.array(solver),
                n_uniform=np.array(n_uniform), a_tc=np.array(M.A_TC))
    sync_to_phone(path)


def initialize_worker(bg_tag, N, n_uniform, solver, a_tc):
    global _WORKER_BG, _WORKER_N, _WORKER_N_UNIFORM
    _WORKER_BG = bf_bg(str(Path(M.RUN) / f"cmb_bg_{bg_tag}.npz"))
    _WORKER_N = N
    _WORKER_N_UNIFORM = n_uniform
    M.A_TC = a_tc


def compute_one(item):
    i, k_mpc, lmax = item
    start = time.monotonic()
    k = k_mpc / M.H0_MPC
    states = M.solve_k(k, _WORKER_BG, _WORKER_N)
    source = M.source_grid(k, states, _WORKER_BG, _WORKER_N)
    theta = M.theta_l_uniform(source, lmax, k,
                              n_uniform=_WORKER_N_UNIFORM)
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
    ap.add_argument("--grid-file", default=None,
                    help="optional .npy with the k grid (Mpc^-1)")
    ap.add_argument("--kmin", type=float, default=1e-5)
    ap.add_argument("--kmax", type=float, default=0.3)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--solver", default="LSODA",
                    choices=["LSODA", "Radau", "DOP853", "RK45", "BDF"])
    ap.add_argument("--n-uniform", type=int, default=10000)
    ap.add_argument("--ztc", type=float, default=None,
                    help="tight-coupling redshift (default 5000)")
    ap.add_argument("--sync-every", type=int, default=1,
                    help="upload checkpoint every N completed k (0=never)")
    ap.add_argument("--stall-timeout", type=float, default=3600.0,
                    help="abort after this many seconds without a completed "
                         "k (0 disables the guard)")
    ap.add_argument("--reuse-tag", action="append", default=[],
                    help="copy completed k from another checkpoint (repeatable)")
    ap.add_argument("--only-index", type=int,
                    help="compute only this zero-based k-grid index (0 is kmin)")
    ap.add_argument("--no-sync", action="store_true",
                    help="keep checkpoints local instead of uploading each one")
    args = ap.parse_args()
    if args.grid_file is None:
        if (args.nk < 2 or args.lmax < 2 or args.workers < 1
                or not (0 < args.kmin < args.kmax)):
            ap.error("require nk>=2, lmax>=2, workers>=1, and 0<kmin<kmax")
        ks = np.geomspace(args.kmin, args.kmax, args.nk)
    else:
        if args.lmax < 2 or args.workers < 1 or args.n_uniform < 100:
            ap.error("require lmax>=2, workers>=1, n_uniform>=100")
        ks = np.load(args.grid_file)
        ks = np.asarray(ks, dtype=np.float64)
        if ks.ndim != 1 or len(ks) < 2 or np.any(np.diff(ks) <= 0):
            ap.error("--grid-file must be a 1-D increasing k grid")
        args.nk = len(ks)
        args.kmin = float(ks[0]); args.kmax = float(ks[-1])
    if args.only_index is not None and not 0 <= args.only_index < args.nk:
        ap.error("--only-index must be within the k grid")
    if args.ztc is not None and args.ztc <= 0:
        ap.error("--ztc must be positive")
    a_tc = 1.0 / (1.0 + args.ztc) if args.ztc is not None else DEFAULT_A_TC
    M.A_TC = a_tc
    solver_name = args.solver
    bg_tag = args.bg_tag or args.tag
    checkpoint = Path(M.RUN) / f"cmb11b_checkpoint_{args.tag}.npz"
    final = Path(M.RUN) / f"cmb11b_cl_{args.tag}.npz"
    report_id = datetime.now().astimezone().strftime("%Y%m%dT%H%M%S")
    report_path = (Path(M.RUN).parent / "Чекпоинт"
                   / f"cmb11b_run_{args.tag}_{report_id}.md")
    append_run_log(
        report_path,
        f"Запуск: tag={args.tag}; nk={args.nk}; lmax={args.lmax}; "
        f"bg_tag={bg_tag}; workers={args.workers}; solver={solver_name}; "
        f"n_uniform={args.n_uniform}; grid_file={args.grid_file}; "
        f"a_tc={a_tc!r}; ztc={args.ztc}; reuse_tag={args.reuse_tag}; "
        f"sync_every={args.sync_every}; kmin={args.kmin}; "
        f"kmax={args.kmax}; only_index={args.only_index}; "
        f"checkpoint={checkpoint}.",
    )
    try:
        if not args.no_sync and not checkpoint.exists():
            restore_checkpoint(checkpoint)
        TH, done = load_checkpoint(
            checkpoint, ks, args.lmax, args.tag,
            solver=solver_name, n_uniform=args.n_uniform)
    except Exception as exc:
        append_run_log(report_path,
                       "Ошибка при восстановлении или чтении checkpoint.",
                       exc=exc)
        raise
    for reuse in args.reuse_tag:
        try:
            other = Path(M.RUN) / f"cmb11b_checkpoint_{reuse}.npz"
            if not other.exists() and not args.no_sync:
                restore_checkpoint(other)
            THo, doneo = load_checkpoint(
                other, ks, args.lmax, reuse,
                solver=solver_name, n_uniform=args.n_uniform)
        except Exception as exc:
            append_run_log(report_path,
                           f"Reuse {reuse} отброшен: {exc}")
            continue
        copied = doneo & ~done
        TH[copied] = THo[copied]
        done |= copied
        append_run_log(report_path,
                       f"Reuse {reuse}: скопировано {int(copied.sum())} точек.")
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
    pool_breaks = 0
    last_heartbeat = time.monotonic()
    last_done = time.monotonic()
    completed_since_sync = 0
    while pending:
        try:
            with ProcessPoolExecutor(
                    max_workers=workers,
                    initializer=initialize_worker,
                    initargs=(bg_tag, N, args.n_uniform, solver_name, a_tc)
            ) as pool:
                futures = {pool.submit(compute_one, item): item
                           for item in pending}
                unfinished = set(futures)
                while unfinished:
                    completed, unfinished = wait(
                        unfinished, timeout=60, return_when=FIRST_COMPLETED)
                    if not completed:
                        now = time.monotonic()
                        if (args.stall_timeout > 0
                                and now - last_done >= args.stall_timeout):
                            exc = TimeoutError(
                                f"нет завершённых точек {now-last_done:.0f} с "
                                f"(stall-timeout={args.stall_timeout:.0f}); "
                                f"незавершённые индексы="
                                f"{[futures[f][0] for f in unfinished]}")
                            append_run_log(
                                report_path,
                                "Сторож: " + str(exc) +
                                "; чекпоинт сохранён, выход.", exc=exc)
                            raise exc
                        if now - last_heartbeat >= 300:
                            append_run_log(
                                report_path,
                                f"Расчёт продолжается; прошло "
                                f"{now-start:.1f} с; "
                                f"ожидают индексы="
                                f"{[futures[f][0] for f in unfinished]}.",
                            )
                            last_heartbeat = now
                        continue
                    for future in completed:
                        i, theta, elapsed = future.result()
                        TH[i] = theta
                        done[i] = True
                        pool_breaks = 0
                        pending = [item for item in pending if item[0] != i]
                        completed_since_sync += 1
                        last_done = time.monotonic()
                        if not args.no_sync and (
                                args.sync_every <= 0
                                or completed_since_sync >= args.sync_every):
                            save_checkpoint(checkpoint, ks, TH, done,
                                            args.lmax, args.tag,
                                            solver=solver_name,
                                            n_uniform=args.n_uniform)
                            completed_since_sync = 0
                        elif args.no_sync or args.sync_every > 0:
                            atomic_save(checkpoint, ks=ks, TH=TH, done=done,
                                        lmax=np.array(args.lmax),
                                        tag=np.array(args.tag),
                                        solver=np.array(solver_name),
                                        n_uniform=np.array(args.n_uniform),
                                        a_tc=np.array(M.A_TC))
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
            pool_breaks += 1
            append_run_log(
                report_path,
                f"Ошибка BrokenProcessPool; workers={workers}; "
                f"попытка {pool_breaks}/3; "
                f"незавершённые индексы={[item[0] for item in pending]}; "
                f"checkpoint содержит индексы="
                f"{np.flatnonzero(done).tolist()}.",
                exc=exc,
            )
            if workers == 1:
                raise
            if pool_breaks >= 3:
                workers = 1
                append_run_log(
                    report_path,
                    "Три разрыва пула подряд без завершённых точек; "
                    "откат на один воркер (сторож поднимет пул заново).",
                    sync=False,
                )
                print("WARNING: 3 pool breaks in a row without progress; "
                      "falling back to one worker", flush=True)
            pending = [item for item in pending if not done[item[0]]]
            last_done = time.monotonic()
            print(f"WARNING: worker exited unexpectedly ({exc}); "
                  f"resuming {len(pending)} unfinished k with {workers} "
                  f"worker(s), attempt {pool_breaks}/3", flush=True)
        except TimeoutError:
            raise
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
                nk=np.array(args.nk), lmax=np.array(args.lmax),
                solver=np.array(solver_name),
                n_uniform=np.array(args.n_uniform), a_tc=np.array(M.A_TC))
    if not args.no_sync:
        sync_to_phone(final)
    print(f"saved: {final}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
