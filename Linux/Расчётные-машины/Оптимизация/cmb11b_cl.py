"""Parallel, resumable TT + TE + EE calculation for 11b stage 1.

Run from the phone's Linux folder:
    python cmb11b_cl.py --grid-file <grid.npy> --tag <new-tag> \
        --bg-tag stage1_planck --solver LSODA --n-uniform 10000 \
        --ztc 20000 --sync-every 1

Each completed k is atomically checkpointed and synchronized to the phone.
Theta_l and E_l use the uniform-chi projections validated in step 0
(theta_l_uniform / E_l_uniform in cmb11b.py), not the ODE-grid trapezoid.
E_l is the reduced CAMB transfer; the sqrt((l+2)!/(l-2)!) factor enters
only when C_l^EE and C_l^TE are formed.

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
import shutil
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

# Зеркало на телефон есть только там, где стоит launcher.  На runner'е его
# нет, и каждая запись журнала (старт, пульс каждые 300 с, сторож) пыталась
# вызвать бинарь и печатала WARNING; числа от этого не менялись, но журнал
# прогона тонул в шуме.  Решение принимается один раз при импорте: нет
# бинаря — синка нет и предупреждения нет.  Если бинарь есть, а put упал —
# прежнее предупреждение остаётся: это настоящий сигнал.
_HAS_PHONE = shutil.which("omalauncher") is not None
if not _HAS_PHONE:
    print("omalauncher не найден: зеркало журнала и чекпоинтов на телефон "
          "выключено", flush=True)
DEFAULT_A_TC = 1.0 / 20001.0
_WORKER_BG = None
_WORKER_N = None
_WORKER_N_UNIFORM = None
_WORKER_MODE = None
_WORKER_JAC = None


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
    if not _HAS_PHONE:
        return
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
    if sync and _HAS_PHONE:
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


def load_checkpoint(path, ks, lmax, tag, *, solver, n_uniform, a_start,
                    bg_sha256=None, grid_sha256=None, config=None):
    TH = np.zeros((len(ks), lmax - 1), dtype=np.float64)
    EH = np.zeros_like(TH)
    PH = np.zeros_like(TH)
    done = np.zeros(len(ks), dtype=bool)
    nfev_tc = np.zeros(len(ks), dtype=np.int32)
    nfev_full = np.zeros(len(ks), dtype=np.int32)
    if not path.exists():
        return TH, EH, PH, done, nfev_tc, nfev_full

    with np.load(path) as saved:
        if (str(saved["tag"].item()) != tag
                or int(saved["lmax"]) != lmax
                or not np.array_equal(saved["ks"], ks)
                or saved["TH"].shape != TH.shape):
            raise ValueError(
                f"Checkpoint {path} does not match this run; "
                "preserve it and choose a new --tag."
            )
        if "EH" not in saved.files:
            raise ValueError(
                f"Checkpoint {path} has no E transfer (made before TE/EE); "
                "choose a new --tag."
            )
        if saved["EH"].shape != EH.shape:
            raise ValueError(
                f"Checkpoint {path} has EH shape {saved['EH'].shape}, "
                f"expected {EH.shape}."
            )
        if "PH" not in saved.files:
            raise ValueError(
                f"Checkpoint {path} has no Weyl transfer (made before "
                "линзирование); choose a new --tag.")
        if saved["PH"].shape != PH.shape:
            raise ValueError(
                f"Checkpoint {path} has PH shape {saved['PH'].shape}, "
                f"expected {PH.shape}."
            )
        expected = dict(zip(("th_sha256", "proj_sha256", "cmb_sha256"), _HASHES))
        expected.update(config or {})
        for key, value in (("bg_sha256", bg_sha256), ("grid_sha256", grid_sha256)):
            if value is not None:
                expected[key] = value
        for key, value in expected.items():
            if key not in saved or not np.array_equal(saved[key], value):
                raise ValueError(f"{path}: missing or changed {key}. Preserve this checkpoint and start a new tag.")
        mask = saved["done"]
        if mask.shape != done.shape or not np.isin(mask, [0, 1]).all():
            raise ValueError(f"{path}: invalid done mask")
        for key in ("TH", "EH", "PH"):
            arr = saved[key]
            if arr.dtype != np.float64 or not np.isfinite(arr[mask.astype(bool)]).all():
                raise ValueError(f"{path}: invalid completed {key}")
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
        saved_as = (float(saved["a_start"])
                    if "a_start" in saved.files else 1e-6)
        if not np.isclose(saved_as, a_start, rtol=0.0, atol=1e-18):
            raise ValueError(
                f"Checkpoint {path} was made with a_start={saved_as!r}, "
                f"this run uses a_start={a_start!r}; "
                "choose a new --tag.")
        TH[:] = saved["TH"]
        EH[:] = saved["EH"]
        PH[:] = saved["PH"]
        done[:] = saved["done"]
        if "nfev_tc" in saved.files:
            nfev_tc[:] = saved["nfev_tc"]
        if "nfev_full" in saved.files:
            nfev_full[:] = saved["nfev_full"]
    return TH, EH, PH, done, nfev_tc, nfev_full


WEYL_NODES = ("weyl_from_profile", "weyl_l_uniform")


def code_hashes(path=None):
    """(th_sha256, proj_sha256, cmb_sha256) модуля cmb11b.py.

    th_sha256  — AST модуля без узлов проекции: всё, что делает TH/EH
                 (solve_k, source_grid, theta_l_uniform, E_l_uniform).
    proj_sha256 — AST только узлов проекции: точно ли та же Delta_phi,
                 от которой получен PH.
    cmb_sha256 — sha256 текста файла: категорическое «не тот код».

    AST, а не текст: отступы и комментарии не должны двигать хэш, иначе
    G4 будет ловить смену версии вместо ухода с траектории.  Правка
    docstring внутри функции хэш двигает.
    """
    import ast
    import hashlib
    src = Path(path or M.__file__).read_text()
    tree = ast.parse(src)
    weyl = [n for n in tree.body
            if isinstance(n, ast.FunctionDef) and n.name in WEYL_NODES]
    rest = ast.Module(body=[n for n in tree.body if n not in weyl],
                      type_ignores=[])
    th = hashlib.sha256(ast.dump(rest).encode()).hexdigest()
    proj = (hashlib.sha256("".join(ast.dump(n) for n in weyl).encode())
            .hexdigest() if weyl else "none")
    return th, proj, hashlib.sha256(src.encode()).hexdigest()


# Хэши берутся один раз при импорте: это код, которым реально посчитаны
# строки, а не файл на диске к моменту записи чекпоинта.
_HASHES = code_hashes()


def save_checkpoint(path, ks, TH, EH, PH, done, lmax, tag, *,
                    solver, n_uniform, nfev_tc=None, nfev_full=None,
                    bg_sha256=None, grid_sha256=None, config=None):
    arrays = dict(ks=ks, TH=TH, EH=EH, PH=PH, done=done,
                  lmax=np.array(lmax), tag=np.array(tag),
                  solver=np.array(solver), n_uniform=np.array(n_uniform),
                  a_tc=np.array(M.A_TC), a_start=np.array(M.A_START),
                  th_sha256=np.array(_HASHES[0]),
                  proj_sha256=np.array(_HASHES[1]),
                  cmb_sha256=np.array(_HASHES[2]))

    if nfev_tc is not None:
        arrays["nfev_tc"] = np.asarray(nfev_tc, dtype=np.int32)
    if nfev_full is not None:
        arrays["nfev_full"] = np.asarray(nfev_full, dtype=np.int32)
    if bg_sha256 is not None:
        arrays["bg_sha256"] = np.array(bg_sha256)
    if grid_sha256 is not None:
        arrays["grid_sha256"] = np.array(grid_sha256)
    arrays.update(config or {})
    atomic_save(path, **arrays)
    sync_to_phone(path)


def sha256_file(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def initialize_worker(bg_tag, N, n_uniform, solver, a_tc, physical_bg,
                      a_start, num_mode=None, jac_sparse=False):
    global _WORKER_BG, _WORKER_N, _WORKER_N_UNIFORM, _WORKER_MODE
    global _WORKER_JAC
    path = str(Path(M.RUN) / f"cmb_bg_{bg_tag}.npz")
    _WORKER_BG = M.Bg(path) if physical_bg else bf_bg(path)
    h = M.bg_h(_WORKER_BG)
    M.set_h0(h)
    _WORKER_N = N
    _WORKER_N_UNIFORM = n_uniform
    M.A_TC = a_tc
    M.A_START = a_start
    _WORKER_MODE = num_mode
    _WORKER_JAC = (M.jac_pattern_family(M.LMAX)
                   if jac_sparse and getattr(_WORKER_BG, "family", False)
                   else None)


def compute_one(item):
    i, k_mpc, lmax = item
    start = time.monotonic()
    k = k_mpc / M.h0()
    stats = {}
    states = M.solve_k(k, _WORKER_BG, _WORKER_N, stats=stats,
                       numerical_mode=_WORKER_MODE,
                       jac_sparsity=_WORKER_JAC)
    source = M.source_grid(k, states, _WORKER_BG, _WORKER_N)
    theta = M.theta_l_uniform(source, lmax, k,
                              n_uniform=_WORKER_N_UNIFORM)
    e_red = M.E_l_uniform(source, lmax, k,
                          n_uniform=_WORKER_N_UNIFORM)
    phi = M.weyl_l_uniform(source, lmax, k,
                           n_uniform=_WORKER_N_UNIFORM)
    return (i, theta, e_red, phi, int(stats["nfev_tc"]),
            int(stats["nfev_full"]), time.monotonic() - start)


def te_zero_crossings(y, ls):
    """Положения нулей по линейной интерполяции между узлами сетки l."""
    y = np.asarray(y, dtype=float)
    ls = np.asarray(ls, dtype=float)
    idx = np.flatnonzero(np.sign(y[:-1]) * np.sign(y[1:]) < 0)
    return np.array([ls[i] - y[i] * (ls[i + 1] - ls[i]) / (y[i + 1] - y[i])
                     for i in idx])


def _camb_params(bg, lmax, *, lensing):
    import camb
    p = camb.CAMBparams()
    if bg is None or "h" not in bg.d.files:
        h = 0.6890
        ombh2 = 0.02237
        omch2 = 0.1200
        nnu = None
    else:
        h = M.bg_h(bg)
        ombh2 = float(bg.Ob)*h*h
        omch2 = float(bg.Oc)*h*h
        if getattr(bg, "family", False):
            omch2 *= 1.0 + float(bg.eps)
            nnu = float(bg.neff)
        else:
            nnu = None
    kw = dict(H0=100.0*h, ombh2=ombh2, omch2=omch2,
              omk=0.0, tau=0.054, mnu=0.0,
              num_massive_neutrinos=0)
    if nnu is not None:
        kw["nnu"] = nnu
    p.set_cosmology(**kw)
    # nonlinear=False обязателен: set_for_lmax при nonlinear=None включает
    # set_nonlinear_lensing(True), т.е. эталонный C_L^phiphi становится
    # нелинейным (halofit). Наш конвейер линейный; сверка 15.12.2026:
    # T2_nl/T2_lin = 1,0000 / 1,199 / 2,335 / 3,890 при k = 0,3/0,5/1,0/2,0,
    # а C_L^phiphi ours/lin = 0,997…1,000 против ours/nl = 0,614…1,000.
    p.set_for_lmax(lmax, lens_potential_accuracy=2 if lensing else 0,
                   nonlinear=False)
    p.DoLensing = bool(lensing)
    p.set_accuracy(AccuracyBoost=2.0)
    p.Accuracy.BessIntBoost = 10.0
    from camb.initialpower import InitialPowerLaw
    p.InitPower = InitialPowerLaw(As=A_S, ns=NS, pivot_scalar=K0)
    return p


def camb_cl(lmax, bg=None):
    import camb
    p = _camb_params(bg, lmax, lensing=False)
    res = camb.get_results(p)
    cls = res.get_cmb_power_spectra(
        p, CMB_unit="muK", raw_cl=True)["unlensed_scalar"]
    sel = slice(2, lmax + 1)
    return cls[sel, 0], cls[sel, 1], cls[sel, 3]


def camb_lensed_ref(lmax, bg=None):
    """Нелинзенный и линзенный спектры CAMB и C_L^phiphi на той же космологии."""
    import camb
    p = _camb_params(bg, lmax, lensing=True)
    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(lmax=lmax, CMB_unit="muK", raw_cl=True)
    len_ = res.get_lensed_scalar_cls(lmax=lmax, CMB_unit="muK", raw_cl=True)
    phi = res.get_lens_potential_cls(lmax=lmax, raw_cl=True)[:, 0]
    return unl[:, 0], unl[:, 1], unl[:, 3], len_[:, 0], len_[:, 1], len_[:, 3], phi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nk", type=int, default=32)
    ap.add_argument("--lmax", type=int, default=1500)
    ap.add_argument("--lensed-lmax", type=int, default=2508,
                    help="максимум l для линзированного выхода (<= --lmax)")
    ap.add_argument("--tag", default="stage1_planck")
    ap.add_argument("--bg-tag", default=None,
                    help="background tag (defaults to --tag)")
    ap.add_argument("--physical-bg", action="store_true",
                    help="use the physical H(a) from the background npz "
                         "(required for the family and its controls)")
    ap.add_argument("--grid-file", default=None,
                    help="optional .npy with the k grid (Mpc^-1)")
    ap.add_argument("--kmin", type=float, default=1e-5)
    ap.add_argument("--kmax", type=float, default=0.3)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--solver", default="LSODA",
                    choices=["LSODA", "Radau", "DOP853", "RK45", "BDF"])
    ap.add_argument("--num-mode", default=None,
                    choices=sorted(M.NUMERICAL_MODES),
                    help="численный режим семейного фона (по умолчанию "
                         "M.DEFAULT_FAMILY_MODE; для нелинейного фона "
                         "игнорируется)")
    ap.add_argument("--point-retries", type=int, default=1,
                    help="сколько раз повторить упавшую точку, не теряя "
                         "остальные (по умолчанию 1)")
    ap.add_argument("--jac-sparse", action="store_true", default=True,
                    help="разреженный шаблон Якобиана для семейного фона "
                         "(по умолчанию включён; сертифицирован тестом 20 "
                         "индексов)")
    ap.add_argument("--no-jac-sparse", dest="jac_sparse",
                    action="store_false",
                    help="плотный Якобиан (эталонные прогоны)")
    ap.add_argument("--n-uniform", type=int, default=10000,
                    help="uniform chi points for T and E (E needs >= 20000)")
    ap.add_argument("--ztc", type=float, default=None,
                    help="tight-coupling redshift (default 20000)")
    ap.add_argument("--a-start", type=float, default=1e-6,
                    help="initial scale factor (default 1e-6)")
    ap.add_argument("--sync-every", type=int, default=1,
                    help="upload checkpoint every N completed k (0=every k)")
    ap.add_argument("--checkpoint-every", type=int, default=1,
                    help="save the local checkpoint every N completed k")
    ap.add_argument("--report-every", type=int, default=1,
                    help="append the per-run report every N completed k")
    ap.add_argument("--stall-timeout", type=float, default=3600.0,
                    help="abort after this many seconds without a completed "
                         "k (0 disables the guard)")
    ap.add_argument("--reuse-tag", action="append", default=[],
                    help="copy completed k from another checkpoint (repeatable)")
    ap.add_argument("--exclude-index", type=int, action="append", default=[],
                    help="k-grid index excluded from C_l as degenerate "
                         "(repeatable; the point must have no data)")
    ap.add_argument("--only-index", type=int,
                    help="compute only this zero-based k-grid index (0 is kmin)")
    ap.add_argument("--index-start", type=int,
                    help="first zero-based k-grid index of a contiguous block")
    ap.add_argument("--index-stop", type=int,
                    help="one past the last index of the block (exclusive)")
    ap.add_argument("--index-step", type=int, default=1,
                    help="stride within the block (default 1; use nshards "
                         "with --index-start=<shard> for a balanced split)")
    ap.add_argument("--no-sync", action="store_true",
                    help="keep checkpoints local instead of uploading each one")
    ap.add_argument("--lensing-tail", default=None,
                    help="checkpoint хвоста k>0.3 (ks, PH): подмешивает "
                         "PH хвоста в C_L^phiphi, не трогая TH/EH и G4")
    args = ap.parse_args()
    global _HAS_PHONE
    if args.no_sync:
        _HAS_PHONE = False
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
    if (args.index_start is None) != (args.index_stop is None):
        ap.error("--index-start and --index-stop must be given together")
    if args.index_start is not None:
        if args.only_index is not None:
            ap.error("--only-index and --index-start/--index-stop are "
                     "mutually exclusive")
        if not 0 <= args.index_start < args.index_stop <= args.nk:
            ap.error("require 0 <= index-start < index-stop <= nk")
        if args.index_step < 1:
            ap.error("--index-step must be >= 1")
    if args.ztc is not None and args.ztc <= 0:
        ap.error("--ztc must be positive")
    if args.a_start <= 0:
        ap.error("--a-start must be positive")
    if args.lensed_lmax > args.lmax:
        ap.error("--lensed-lmax must be <= --lmax")
    if args.checkpoint_every < 1 or args.report_every < 1:
        ap.error("--checkpoint-every and --report-every must be >= 1")
    if args.point_retries < 0:
        ap.error("--point-retries must be >= 0")
    a_tc = 1.0 / (1.0 + args.ztc) if args.ztc is not None else DEFAULT_A_TC
    M.A_START = args.a_start
    M.A_TC = a_tc
    bg_tag = args.bg_tag or args.tag
    bg_path = Path(M.RUN) / f"cmb_bg_{bg_tag}.npz"
    bg_main = M.Bg(str(bg_path)) if args.physical_bg else bf_bg(str(bg_path))
    M.set_h0(M.bg_h(bg_main))
    if getattr(bg_main, "family", False):
        num_mode = args.num_mode or M.DEFAULT_FAMILY_MODE
        if num_mode is None:
            ap.error("для семейного фона нужен --num-mode "
                     "(M.DEFAULT_FAMILY_MODE ещё не выбран)")
        solver_name = num_mode
    else:
        num_mode = None
        solver_name = args.solver
    config = dict(excluded=np.array(sorted(set(args.exclude_index)), dtype=np.int64),
                  physical_bg=args.physical_bg, jac_sparse=args.jac_sparse,
                  driver_sha256=sha256_file(Path(__file__)))
    checkpoint = Path(M.RUN) / f"cmb11b_checkpoint_{args.tag}.npz"
    final = Path(M.RUN) / f"cmb11b_cl_{args.tag}.npz"
    report_id = datetime.now().astimezone().strftime("%Y%m%dT%H%M%S")
    report_path = (Path(M.RUN).parent / "Чекпоинт"
                   / f"cmb11b_run_{args.tag}_{report_id}.md")
    append_run_log(
        report_path,
        f"Запуск: tag={args.tag}; nk={args.nk}; lmax={args.lmax}; "
        f"lensed_lmax={args.lensed_lmax}; "
        f"bg_tag={bg_tag}; physical_bg={args.physical_bg}; "
        f"workers={args.workers}; solver={solver_name}; "
        f"num_mode={num_mode}; "
        f"mode_cfg={M.NUMERICAL_MODES.get(num_mode) if num_mode else None}; "
        f"jac_sparse={args.jac_sparse}; "
        f"point_retries={args.point_retries}; "
        f"n_uniform={args.n_uniform}; grid_file={args.grid_file}; "
        f"a_tc={a_tc!r}; a_start={args.a_start!r}; ztc={args.ztc}; "
        f"reuse_tag={args.reuse_tag}; "
        f"sync_every={args.sync_every}; kmin={args.kmin}; "
        f"kmax={args.kmax}; only_index={args.only_index}; "
        f"index_start={args.index_start}; index_stop={args.index_stop}; "
        f"index_step={args.index_step}; "
        f"checkpoint={checkpoint}.",
    )
    try:
        if not args.no_sync and not checkpoint.exists():
            restore_checkpoint(checkpoint)
        bg_sha = sha256_file(bg_path)
        # Хэш — того файла, который реально загружен (строка выше читает
        # args.grid_file от cwd).  Path(M.RUN) давал FileNotFoundError на
        # runner'е, где сетка лежит в Оптимизация/, а не в Данные-КМВ.
        grid_sha = (sha256_file(Path(args.grid_file))
                    if args.grid_file else None)
        TH, EH, PH, done, nfev_tc, nfev_full = load_checkpoint(
            checkpoint, ks, args.lmax, args.tag,
            solver=solver_name, n_uniform=args.n_uniform,
            a_start=args.a_start, bg_sha256=bg_sha,
            grid_sha256=grid_sha, config=config)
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
            THo, EHo, PHo, doneo, ntc, nfu = load_checkpoint(
                other, ks, args.lmax, reuse,
                solver=solver_name, n_uniform=args.n_uniform,
                a_start=args.a_start, bg_sha256=bg_sha,
                grid_sha256=grid_sha, config=config)
        except Exception as exc:
            append_run_log(report_path,
                           f"Reuse {reuse} отброшен: {exc}")
            continue
        copied = doneo & ~done
        TH[copied] = THo[copied]
        EH[copied] = EHo[copied]
        PH[copied] = PHo[copied]
        nfev_tc[copied] = ntc[copied]
        nfev_full[copied] = nfu[copied]
        done |= copied
        append_run_log(report_path,
                       f"Reuse {reuse}: скопировано {int(copied.sum())} точек.")
    excluded = sorted(set(args.exclude_index))
    for i in excluded:
        if not 0 <= i < args.nk:
            ap.error(f"--exclude-index {i} is outside the k grid")
    if excluded:
        done[excluded] = True
        append_run_log(
            report_path,
            f"Исключённые индексы (в C_l не входят): {excluded}.")
    N = M.make_grid()
    start = time.monotonic()
    if args.only_index is not None:
        pending_indices = ([args.only_index]
                           if not done[args.only_index] else [])
    elif args.index_start is not None:
        pending_indices = [i for i in
                           range(args.index_start, args.index_stop,
                                 args.index_step)
                           if not done[i]]
    else:
        pending_indices = [i for i in range(len(ks)) if not done[i]]
    remaining = len(pending_indices)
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
    completed_since_report = 0
    max_retries = args.point_retries
    attempts = {}

    def save_now():
        save_checkpoint(
            checkpoint, ks, TH, EH, PH, done, args.lmax, args.tag,
            solver=solver_name, n_uniform=args.n_uniform,
            nfev_tc=nfev_tc, nfev_full=nfev_full,
            bg_sha256=bg_sha, grid_sha256=grid_sha, config=config)

    while pending:
        round_failed = set()
        try:
            with ProcessPoolExecutor(
                    max_workers=workers,
                    initializer=initialize_worker,
                    initargs=(bg_tag, N, args.n_uniform, solver_name, a_tc,
                              args.physical_bg, args.a_start, num_mode,
                              args.jac_sparse)
            ) as pool:
                futures = {pool.submit(compute_one, item): item
                           for item in pending}
                unfinished = set(futures)
                while unfinished:
                    completed, unfinished = wait(
                        unfinished, timeout=30, return_when=FIRST_COMPLETED)
                    now = time.monotonic()
                    if now - last_heartbeat >= 300:
                        append_run_log(
                            report_path,
                            f"Расчёт продолжается; прошло {now-start:.1f} с; "
                            f"завершено {int(done.sum())}/{args.nk}; "
                            f"ожидают индексы="
                            f"{[futures[f][0] for f in unfinished]}; "
                            f"повторы после ошибок="
                            f"{sorted(round_failed)}.",
                        )
                        print(f"pulse elapsed={now-start:.1f}s "
                              f"done={int(done.sum())}/{args.nk} "
                              f"pending={[futures[f][0] for f in unfinished]}",
                              flush=True)
                        last_heartbeat = now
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
                        save_now()
                        raise exc
                    if not completed:
                        continue
                    for future in completed:
                        item = futures[future]
                        i = item[0]
                        try:
                            (i, theta, e_red, phi, n_tc, n_full,
                             elapsed) = future.result()
                        except Exception as exc:
                            round_failed.add(i)
                            attempts[i] = attempts.get(i, 0) + 1
                            append_run_log(
                                report_path,
                                f"Точка упала: индекс={i}; "
                                f"k_mpc_inv={item[1]:.12g}; "
                                f"попытка={attempts[i]}/{max_retries+1}; "
                                f"остальные точки продолжаются; "
                                f"чекпоинт сохранён.",
                                exc=exc)
                            save_now()
                            print(f"WARNING: point index={i} failed "
                                  f"attempt {attempts[i]}/{max_retries+1}: "
                                  f"{type(exc).__name__}: {exc}", flush=True)
                            continue
                        round_failed.discard(i)
                        attempts.pop(i, None)
                        for row in (theta, e_red, phi):
                            if np.shape(row) != TH[i].shape or not np.isfinite(row).all():
                                raise ValueError(f"invalid transfer row {i}")
                        TH[i] = theta
                        EH[i] = e_red
                        PH[i] = phi
                        nfev_tc[i] = n_tc
                        nfev_full[i] = n_full
                        done[i] = True
                        pool_breaks = 0
                        pending = [it for it in pending if it[0] != i]
                        last_done = time.monotonic()
                        # Требование трассы: чекпоинт после каждой точки,
                        # а не раз в N; иначе падение future.result() теряет
                        # уже посчитанные точки.
                        save_now()
                        completed_since_report += 1
                        if completed_since_report >= args.report_every:
                            message = (f"Точка завершена: индекс={i}; "
                                       f"k_mpc_inv={ks[i]:.12g}; "
                                       f"время расчёта={elapsed:.1f} с; "
                                       f"завершённые индексы="
                                       f"{np.flatnonzero(done).tolist()}.")
                            append_run_log(report_path, message)
                            completed_since_report = 0
                        print(f"k {i + 1}/{args.nk} ({ks[i]:.6g} Mpc^-1) "
                              f"done in {elapsed:.1f}s; "
                              f"{np.count_nonzero(~done)} remain; "
                              f"elapsed {time.monotonic()-start:.1f}s",
                              flush=True)
            if round_failed:
                exhausted = sorted(
                    i for i in round_failed
                    if attempts.get(i, 0) > max_retries)
                if exhausted:
                    exc = RuntimeError(
                        f"Точки не посчитаны после {max_retries+1} попыток: "
                        f"индексы={exhausted}; чекпоинт сохранён; "
                        f"остальные завершённые точки сохранены.")
                    append_run_log(
                        report_path,
                        f"Ошибка расчёта: {exc}; workers={workers}; "
                        f"незавершённые индексы="
                        f"{[item[0] for item in pending]}; "
                        f"чекпоинт содержит индексы="
                        f"{np.flatnonzero(done).tolist()}.",
                        exc=exc)
                    save_now()
                    raise exc
                pending = [item for item in pending
                           if item[0] in round_failed]
                last_done = time.monotonic()
                print(f"WARNING: retrying failed points "
                      f"{[item[0] for item in pending]} "
                      f"(attempts {[attempts[i] for i in round_failed]})",
                      flush=True)
                continue
        except BrokenProcessPool as exc:
            pool_breaks += 1
            pending = [item for item in pending if not done[item[0]]]
            save_now()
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
            last_done = time.monotonic()
            print(f"WARNING: worker exited unexpectedly ({exc}); "
                  f"resuming {len(pending)} unfinished k with {workers} "
                  f"worker(s), attempt {pool_breaks}/3", flush=True)
        except TimeoutError:
            save_now()
            raise
        except Exception as exc:
            save_now()
            append_run_log(
                report_path,
                f"Ошибка расчёта; workers={workers}; "
                f"незавершённые индексы={[item[0] for item in pending]}; "
                f"checkpoint содержит индексы="
                f"{np.flatnonzero(done).tolist()}.",
                exc=exc,
            )
            raise

    save_checkpoint(checkpoint, ks, TH, EH, PH, done, args.lmax, args.tag,
                    solver=solver_name, n_uniform=args.n_uniform,
                    nfev_tc=nfev_tc, nfev_full=nfev_full,
                    bg_sha256=bg_sha, grid_sha256=grid_sha, config=config)
    if not args.no_sync:
        sync_to_phone(checkpoint)

    # Зоны классификатора G4 — отдельным файлом и до всякого сравнения с
    # чекпоинтом (prereg, порядок пересмотра): r_i считает другой скрипт,
    # который читает этот файл.  nfev точки = nfev_tc + nfev_full: работа
    # обеих стадий решателя; порог зоны — 3*median этого числа.
    import json
    counted = done & (nfev_full > 0)
    nfev_sum = (nfev_tc + nfev_full)[counted].astype(int)
    med = float(np.median(nfev_sum))
    p90 = float(np.percentile(nfev_sum, 90))
    stable = nfev_sum > 3.0*med
    zones = dict(
        tag=args.tag, n_points=int(counted.sum()),
        nfev_definition="nfev_tc+nfev_full",
        median_nfev=med, p90_nfev=p90,
        max_nfev=float(nfev_sum.max()),
        stable_threshold=3.0*med,
        n_stable=int(stable.sum()),
        stable_fraction=float(stable.mean()),
        trigger_v2=bool(nfev_sum.max() < 3.0*med),
        nfev=nfev_sum.tolist(),
        indices=np.flatnonzero(counted).tolist(),
        excluded=sorted(set(args.exclude_index)),
    )
    zones_path = Path(M.RUN) / f"weyl_zones_{args.tag}.json"
    zones_path.write_text(json.dumps(zones))
    append_run_log(report_path,
                   f"Зоны G4: median nfev={med:.0f}, p90={p90:.0f}, "
                   f"стойких {int(stable.sum())}/{int(counted.sum())}; "
                   f"файл {zones_path.name}.")
    print(f"G4 zones: median nfev={med:.0f}, p90={p90:.0f}, stable="
          f"{int(stable.sum())}/{int(counted.sum())}, "
          f"trigger_v2={zones['trigger_v2']}; {zones_path}", flush=True)

    if args.only_index is not None:
        append_run_log(
            report_path,
            f"Точечный прогон завершён: index={args.only_index}. "
            "Полный C_l намеренно не рассчитывался.",
        )
        print("Single k point complete; full C_l calculation skipped.",
              flush=True)
        return 0

    if args.index_start is not None:
        requested = range(args.index_start, args.index_stop, args.index_step)
        missing = [i for i in requested if not done[i]]
        if missing:
            exc = RuntimeError(
                f"Shard is incomplete: {len(missing)} requested k missing, "
                f"first indices {missing[:10]}")
            append_run_log(report_path, "Неполный шард; C_l не сохранялся.",
                           exc=exc)
            raise exc
        append_run_log(
            report_path,
            f"Шард завершён: index_start={args.index_start}; "
            f"index_stop={args.index_stop}; index_step={args.index_step}. "
            "Полный C_l намеренно не рассчитывался; его считает merge-job.",
        )
        print("Shard complete; full C_l calculation skipped.", flush=True)
        return 0

    if not np.all(done):
        exc = RuntimeError("Not all k points are complete; refusing C_l output")
        append_run_log(report_path, "Неполная k-сетка; C_l не сохранялся.", exc=exc)
        raise exc

    ls = np.arange(2, args.lmax + 1)
    base = (ks / K0)[:, None]**(NS - 1.0)
    pref = (16.0 * np.pi / 9.0) * A_S
    keep = np.ones(args.nk, dtype=bool)
    keep[excluded] = False
    kept = np.flatnonzero(keep)
    runs = np.split(kept, np.flatnonzero(np.diff(kept) > 1) + 1)

    def integrate(y):
        return sum(np.trapezoid(y[r], x=np.log(ks[r]), axis=0)
                   for r in runs)

    Cl_TT_dimless = pref * integrate(TH**2 * base)
    ctnorm = (ls - 1.0) * ls * (ls + 1.0) * (ls + 2.0)
    E_full = EH * np.sqrt(ctnorm)[None, :]
    Cl_EE_dimless = pref * integrate(E_full**2 * base)
    Cl_TE_dimless = pref * integrate(TH * E_full * base)

    tail_ks = tail_ph = None
    tail_tag = ""
    tail_sha = ""
    if args.lensing_tail:
        tail_path = Path(args.lensing_tail)
        with np.load(tail_path) as t:
            tail_ks = np.asarray(t["ks"], dtype=float)
            tail_ph = np.asarray(t["PH"], dtype=float)
            t_done = t["done"]
            if (tail_ks.ndim != 1 or not tail_ks.size or not np.isfinite(tail_ks).all()
                    or np.any(np.diff(tail_ks) <= 0) or not np.isfinite(tail_ph).all()
                    or t_done.shape != tail_ks.shape or not np.all(t_done == 1)):
                raise ValueError(f"invalid lensing tail {tail_path}")
            if "bg_sha256" not in t or not str(t["bg_sha256"].item()):
                raise ValueError("tail has no background provenance")
            t_bg = str(t["bg_sha256"].item()) if "bg_sha256" in t.files else ""
            t_lmax = int(t["lmax"]) if "lmax" in t.files else args.lmax
            tail_tag = str(t["tag"].item()) if "tag" in t.files else tail_path.stem
        tail_sha = sha256_file(tail_path)
        if t_lmax != args.lmax:
            raise RuntimeError(
                f"Хвост {tail_path}: lmax={t_lmax}, а прогон {args.lmax}")
        if t_bg and t_bg != bg_sha:
            raise RuntimeError(
                f"Хвост {tail_path}: bg_sha256={t_bg[:16]}…, а прогон "
                f"{bg_sha[:16]}…")
        if not np.all(t_done):
            raise RuntimeError(
                f"Хвост {tail_path} неполный: "
                f"{int(np.sum(t_done))}/{len(t_done)} точек")
        if tail_ph.shape != (len(tail_ks), args.lmax - 1):
            raise RuntimeError(
                f"Хвост {tail_path}: PH формы {tail_ph.shape}, ожидалось "
                f"({len(tail_ks)}, {args.lmax - 1})")
        if tail_ks[0] <= ks[-1]:
            raise RuntimeError(
                f"Хвост {tail_path} начинается на k={tail_ks[0]:.6g}, "
                f"а сетка кончается на {ks[-1]:.6g}")
        print(f"Хвост n={len(tail_ks)}: k={tail_ks[0]:.5f}…{tail_ks[-1]:.5f} "
              f"Mpc^-1; tag={tail_tag}; sha256={tail_sha[:16]}…; "
              f"bg={t_bg[:12]}…", flush=True)
        ks_pp = np.concatenate([ks, tail_ks])
        PH_pp = np.vstack([PH, tail_ph])
        keep_pp = np.concatenate([keep, np.ones(len(tail_ks), dtype=bool)])
        kept_pp = np.flatnonzero(keep_pp)
        runs_pp = np.split(kept_pp,
                           np.flatnonzero(np.diff(kept_pp) > 1) + 1)
        base_pp = (ks_pp / K0)[:, None]**(NS - 1.0)
        Cl_PP_dimless = pref * sum(
            np.trapezoid((PH_pp**2 * base_pp)[r], x=np.log(ks_pp[r]), axis=0)
            for r in runs_pp)
    else:
        Cl_PP_dimless = pref * integrate(PH**2 * base)
    Cl_TT_uK2 = Cl_TT_dimless * T_CMB_UK**2
    Cl_EE_uK2 = Cl_EE_dimless * T_CMB_UK**2
    Cl_TE_uK2 = Cl_TE_dimless * T_CMB_UK**2
    Clc_TT, Clc_EE, Clc_TE = camb_cl(args.lmax, bg_main)
    hi = min(1500, args.lmax)
    sel = (ls >= 30) & (ls <= hi)
    print(f"TT 30-{hi}: max |Δ/T| = "
          f"{np.max(np.abs(Cl_TT_uK2[sel]/Clc_TT[sel]-1)):.4%}")
    print(f"EE 30-{hi}: max |Δ/T| = "
          f"{np.max(np.abs(Cl_EE_uK2[sel]/Clc_EE[sel]-1)):.4%}")
    print(f"TE 30-{hi}: corr = "
          f"{np.corrcoef(Cl_TE_uK2[sel], Clc_TE[sel])[0, 1]:.4f}; "
          f"max |Δ|/max|CAMB| = "
          f"{np.max(np.abs(Cl_TE_uK2[sel]-Clc_TE[sel])) / np.max(np.abs(Clc_TE[sel])):.4%}")
    print("\n l    TT own     TT CAMB    ratio    "
          "EE own     EE CAMB    ratio    TE own     TE CAMB    ratio")
    for ell in [2, 5, 10, 20, 30, 50, 80, 100, 150, 200, 250, 300,
                400, 500, 600, 700, 800, 900, 1000, 1200, 1500]:
        if ell <= args.lmax:
            i = ell - 2
            print(f"{ell:5d} {Cl_TT_uK2[i]:11.4e} {Clc_TT[i]:11.4e} "
                  f"{Cl_TT_uK2[i]/Clc_TT[i]:8.4f}  "
                  f"{Cl_EE_uK2[i]:11.4e} {Clc_EE[i]:11.4e} "
                  f"{Cl_EE_uK2[i]/Clc_EE[i]:8.4f}  "
                  f"{Cl_TE_uK2[i]:11.4e} {Clc_TE[i]:11.4e} "
                  f"{Cl_TE_uK2[i]/Clc_TE[i]:8.4f}")

    # --- линзирование: C_L^phiphi из Weyl-переноса, затем оператор CAMB ---
    # Свёртка идёт по l' до lmax_conv по формуле CAMB (LensingExtrapLmax при
    # LensAccuracyBoost=2), выше args.lmax входы продолжаются шаблоном CAMB:
    # без этого приращение ΔC_l на l >= 500 уезжает на 0.4-1.1% от C_l
    # (измерено 13.12.2026, см. отчёт weyl_budget/ворота).
    lmax_out = int(min(args.lensed_lmax, args.lmax))
    lsm = np.arange(args.lmax + 1, dtype=float)
    fac_l = lsm*(lsm + 1.0)/(2.0*np.pi)
    cls_in = np.zeros((args.lmax + 1, 4))
    cls_in[2:, 0] = Cl_TT_uK2 * fac_l[2:]
    cls_in[2:, 1] = Cl_EE_uK2 * fac_l[2:]
    cls_in[2:, 3] = Cl_TE_uK2 * fac_l[2:]
    # clpp у CAMB zero-based: индекс = L, а ряд начинается с L=2, поэтому
    # массив длиной lmax+1 с нулями на 0..1 (13.12.2026 здесь передавался
    # ряд длины lmax-1 и merge падал: shapes (2709,) vs (2707,)).
    clpp = np.zeros(args.lmax + 1)
    clpp[2:] = (lsm[2:]*(lsm[2:] + 1.0))**2 * Cl_PP_dimless / (2.0*np.pi)
    lmax_conv = int(min(8000, lmax_out + 50
                        + np.ceil((0.45*lmax_out + 400.0)*2.0)))
    from camb.correlations import lensed_cls
    lens = lensed_cls(cls_in, clpp, lmax=lmax_conv, lmax_lensed=lmax_out,
                      sampling_factor=2.8, theta_max=np.pi/16.0,
                      use_lensing_template=True, low_l_ee_taper=True)
    fac_out = fac_l[2:lmax_out + 1]
    Cl_TT_lens = lens[2:, 0]/fac_out
    Cl_EE_lens = lens[2:, 1]/fac_out
    Cl_TE_lens = lens[2:, 3]/fac_out
    (uTT, uEE, uTE, rTT, rEE, rTE, pp) = camb_lensed_ref(lmax_out, bg_main)
    ls_out = np.arange(2, lmax_out + 1)
    dTT = Cl_TT_lens - Cl_TT_uK2[:lmax_out - 1]
    dEE = Cl_EE_lens - Cl_EE_uK2[:lmax_out - 1]
    dTE = Cl_TE_lens - Cl_TE_uK2[:lmax_out - 1]
    rTT_in = rTT[2:] - uTT[2:]
    rEE_in = rEE[2:] - uEE[2:]
    rTE_in = rTE[2:] - uTE[2:]
    g1 = ls_out >= 500
    g2 = ls_out >= 1000
    print("\n--- G1 (приращение, l>=500) ---", flush=True)
    for name, d, r, u in (("TT", dTT, rTT_in, uTT[2:]),
                          ("EE", dEE, rEE_in, uEE[2:])):
        print(f"{name}: max|Δours−ΔCAMB|/C_unl = "
              f"{np.max(np.abs(d[g1] - r[g1])/u[g1]):.4%}", flush=True)
    print("--- G2 (отношение приращений, l>=1000) ---", flush=True)
    for name, d, r in (("TT", dTT, rTT_in), ("EE", dEE, rEE_in)):
        print(f"{name}: max|Δours/ΔCAMB−1| = "
              f"{np.max(np.abs(d[g2]/r[g2] - 1.0)):.4%}", flush=True)
    print("--- G3 (TE) ---", flush=True)
    print(f"TE: max|Δours−ΔCAMB| / max|ΔCAMB| = "
          f"{np.max(np.abs(dTE - rTE_in))/np.max(np.abs(rTE_in)):.4%}; "
          f"max|Δ| = {np.max(np.abs(dTE - rTE_in)):.3e} uK^2", flush=True)
    z_ours = te_zero_crossings(Cl_TE_lens, ls_out)
    z_camb = te_zero_crossings(rTE[2:], ls_out)
    z_ref = z_camb[(z_camb > 30.0) & (z_camb < 2400.0)]
    if len(z_ref) and len(z_ours):
        dz = np.array([np.min(np.abs(z_ours - z)) for z in z_ref])
        print(f"TE нули: у CAMB {len(z_ref)} в 30<l<2400, у нас {len(z_ours)}; "
              f"max Δl = {dz.max():.2f} при l={z_ref[np.argmax(dz)]:.0f}, "
              f"медиана Δl = {np.median(dz):.2f}", flush=True)
    else:
        print(f"TE нули: у CAMB {len(z_ref)}, у нас {len(z_ours)} — "
              "сравнение невозможно", flush=True)
    print("--- C_L^phiphi: ours/CAMB ---", flush=True)
    for ell in (2, 5, 10, 30, 100, 300, 1000, 2000):
        if 0 <= ell <= lmax_out:
            print(f"  L={ell:5d}  {Cl_PP_dimless[ell-2]:11.4e}  "
                  f"{pp[ell]:11.4e}  {Cl_PP_dimless[ell-2]/pp[ell]:8.4f}",
                  flush=True)

    atomic_save(final, ks=ks, TH=TH, EH=EH, PH=PH,
                Cl_TT_dimless=Cl_TT_dimless,
                Cl_EE_dimless=Cl_EE_dimless,
                Cl_TE_dimless=Cl_TE_dimless,
                Cl_PP_dimless=Cl_PP_dimless,
                Cl_dimless=Cl_TT_dimless,
                Cl_uK2=Cl_TT_uK2,
                Cl_EE_uK2=Cl_EE_uK2, Cl_TE_uK2=Cl_TE_uK2,
                Cl_TT_lens_uK2=Cl_TT_lens,
                Cl_EE_lens_uK2=Cl_EE_lens,
                Cl_TE_lens_uK2=Cl_TE_lens,
                Cl_camb_uK2=Clc_TT, Cl_camb_EE_uK2=Clc_EE,
                Cl_camb_TE_uK2=Clc_TE,
                Cl_camb_TT_lens_uK2=rTT[2:], Cl_camb_EE_lens_uK2=rEE[2:],
                Cl_camb_TE_lens_uK2=rTE[2:],
                Cl_camb_PP=pp, lmax_lensed=np.array(lmax_out),
                lmax_conv=np.array(lmax_conv),
                ls=ls, ls_lensed=ls_out,
                nk=np.array(args.nk), lmax=np.array(args.lmax),
                solver=np.array(solver_name),
                n_uniform=np.array(args.n_uniform), a_tc=np.array(M.A_TC),
                a_start=np.array(M.A_START),
                bg_sha256=np.array(bg_sha),
                grid_sha256=np.array(grid_sha if grid_sha else ""),
                tail_tag=np.array(tail_tag),
                tail_sha256=np.array(tail_sha),
                ks_tail=np.array(tail_ks if tail_ks is not None else []),
                PH_tail=np.array(tail_ph if tail_ph is not None else []),
                excluded=np.array(excluded, dtype=int))
    if not args.no_sync:
        sync_to_phone(final)
    print(f"saved: {final}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
