"""G0 после починки, k=0,3: референс n=200k блоками, с пульсом и кэшем.

Предыдущий прогон убит за молчание: референс n=200000 при k=0,3 идёт ~60 мин
(стоимость `spherical_jn` растёт с l: 0,10 с на блок из 8 l при l=2 против
13,6 с при l=2700), а пульс печатался только на границах стадий.  Здесь
l идёт блоками по 24: между блоками пульс (≤45 с тишины) и сброс частичного
референса в npz, чтобы убийство не теряло прогресс.

Критерий (prereg v1.3/v1.3a, до прогона):
  |Delta(n) - Delta_ref|/max|Delta_ref| <= 1e-4  при n = 10000 и 15000,
  Delta_ref: n = 200000, n_log = 2000, все l = 2..2708;
  n = 10k/15k: n_log = 400 (prereg v1.3: референс 2000, проекции 400).
  затем G0: max|Delta(10k) - Delta(15k)|/max|Delta_phi| <= 5e-4.

Три режима:
  по умолчанию — референс (с кэшем), 10k, 15k и вердикт на одной машине;
  --shard s --shards S --shard-out f — срез l для шарда s, в npz;
  --merge f... [--verdict-json g] — собрать срезы и посчитать вердикт.

Шард точен, а не приблизителен: хи-сетка зависит только от n и n_log,
сплайн — только от профиля, поэтому Delta_l не зависит от того, какие ещё
l считаются рядом.  Срез — это распараллеливание, не смена квадратуры;
merge проверяет это по покрытию l, а не на слово.
"""
import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M
from cmb11b_cl import code_hashes

T0 = time.time()
HERE = Path(__file__).resolve().parent
PROFILE = HERE / "weyl_profile_k02_k03_20261213.npz"
LS = np.arange(2, 2709)
BLOCK = 24
N_LOG = 400
N_LOG_REF = 2000
N_REF = 200000
N_A = 10000
N_B = 15000
VERSIONS = (f"python {platform.python_version()} numpy {np.__version__} "
            f"scipy {scipy.__version__}")


def pulse(msg):
    print(f"[пульс {time.time()-T0:7.1f} с] {msg}", flush=True)


def profile_sha256():
    return hashlib.sha256(PROFILE.read_bytes()).hexdigest()


def save_cache(path, ref, done):
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as stream:
        np.savez(stream, ref=ref, done=np.array(done), ls=LS)
        stream.flush()
    tmp.replace(path)


def projection(chi, phiw, k, chi_rec, n, n_log, ls, cache=None):
    out = np.zeros(len(ls))
    done = 0
    if cache is not None and cache.exists():
        with np.load(cache) as d:
            if not np.array_equal(d["ls"], LS) or len(ls) != len(LS):
                raise SystemExit(f"{cache.name}: кэш не на полной сетке l")
            out[:] = d["ref"]
            done = int(d["done"])
        pulse(f"кэш {cache.name}: готово {done}/{len(ls)} l")
    for start in range(done, len(ls), BLOCK):
        part = ls[start:start + BLOCK]
        out[start:start + len(part)] = M.weyl_from_profile(
            chi, phiw, part, k, chi_rec, n_uniform=n, n_log=n_log, chunk=8)
        if cache is not None:
            save_cache(cache, out, start + len(part))
        pulse(f"n={n}, n_log={n_log}: l до {int(part[-1])}, "
              f"max|Delta|={np.max(np.abs(out[:start+len(part)])):.3e}")
    return out


def numbers(ref, a, b):
    m = float(np.max(np.abs(ref)))
    ea = np.abs(a - ref) / m
    eb = np.abs(b - ref) / m
    eab = np.abs(a - b) / m
    return m, ea, eb, eab


def report(k, ref, a, b):
    m, ea, eb, eab = numbers(ref, a, b)
    ja, jb, jab = int(np.argmax(ea)), int(np.argmax(eb)), int(np.argmax(eab))
    print(f"k={k}: max|Delta_ref|={m:.6e}")
    print(f"  n=10k: err={ea[ja]:.3e} при l={LS[ja]}")
    print(f"  n=15k: err={eb[jb]:.3e} при l={LS[jb]}")
    print(f"  10k vs 15k: {eab[jab]:.3e} при l={LS[jab]}")
    ok = ea[ja] <= 1e-4 and eb[jb] <= 1e-4 and eab[jab] <= 5e-4
    print(f"  критерий 1e-4: 10k {'PASS' if ea[ja] <= 1e-4 else 'FAIL'}, "
          f"15k {'PASS' if eb[jb] <= 1e-4 else 'FAIL'}")
    print(f"  G0 5e-4: {'PASS' if eab[jab] <= 5e-4 else 'FAIL'}")
    for ell in (2, 5, 10, 30, 100, 1000, 2708):
        j = int(np.argmin(np.abs(LS - ell)))
        print(f"    l={LS[j]:5d}  ref={ref[j]: .6e}  "
              f"err10k={ea[j]:.2e}  err15k={eb[j]:.2e}")
    print("ИТОГ:", "PASS" if ok else "FAIL")
    return dict(max_abs_ref=m,
                err_10k=float(ea[ja]), l_10k=int(LS[ja]),
                err_15k=float(eb[jb]), l_15k=int(LS[jb]),
                pair=float(eab[jab]), l_pair=int(LS[jab]),
                pass_=bool(ok))


def merge(k, files, verdict_json):
    parts = []
    for name in files:
        with np.load(name) as d:
            parts.append(dict(
                ls=d["ls"].astype(int), ref=d["ref"], a=d["a"], b=d["b"],
                i0=int(d["i0"]), i1=int(d["i1"]), k=float(d["k"]),
                proj_sha256=str(d["proj_sha256"]),
                cmb_sha256=str(d["cmb_sha256"]),
                profile_sha256=str(d["profile_sha256"]),
                versions=str(d["versions"])))
    if not parts:
        raise SystemExit("нет срезов")
    parts.sort(key=lambda p: p["i0"])
    covered = 0
    for p in parts:
        if p["i0"] != covered:
            raise SystemExit(
                f"дыра/нахлёст: ждали i0={covered}, есть {p['i0']}..{p['i1']}")
        if p["i1"] - p["i0"] != len(p["ls"]):
            raise SystemExit(f"срез {p['i0']}..{p['i1']}: длина {len(p['ls'])}")
        covered = p["i1"]
    if covered != len(LS):
        raise SystemExit(f"покрытие {covered} из {len(LS)} l")
    for field in ("proj_sha256", "cmb_sha256", "profile_sha256", "versions"):
        vals = {p[field] for p in parts}
        if len(vals) != 1:
            raise SystemExit(f"{field} разный у срезов: {sorted(vals)}")
    ks = {p["k"] for p in parts}
    if ks != {k}:
        raise SystemExit(f"k срезов {ks} != {k}")
    ls = np.concatenate([p["ls"] for p in parts])
    if not np.array_equal(ls, LS):
        raise SystemExit("l срезов не 2..2708")
    ref = np.concatenate([p["ref"] for p in parts])
    a = np.concatenate([p["a"] for p in parts])
    b = np.concatenate([p["b"] for p in parts])
    pulse(f"merge: {len(parts)} срезов, {len(ls)} l, "
          f"proj_sha256={parts[0]['proj_sha256'][:12]}, "
          f"профиль {parts[0]['profile_sha256'][:12]}")
    print(f"версии: {parts[0]['versions']}")
    verdict = report(k, ref, a, b)
    verdict.update(k=k, proj_sha256=parts[0]["proj_sha256"],
                   cmb_sha256=parts[0]["cmb_sha256"],
                   profile_sha256=parts[0]["profile_sha256"],
                   versions=parts[0]["versions"],
                   shards=len(parts), l_max=int(ls[-1]))
    if verdict_json:
        out = Path(verdict_json)
        out.write_text(json.dumps(verdict, ensure_ascii=False, indent=2) + "\n")
        print(f"вердикт: {out}")
    return verdict


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=float, default=0.3, help="k в Мпк^-1")
    ap.add_argument("--bg", default="cmb_bg_stage1_planck.npz")
    ap.add_argument("--shard", type=int, default=None)
    ap.add_argument("--shards", type=int, default=16)
    ap.add_argument("--shard-out", default=None)
    ap.add_argument("--merge", nargs="+", default=None)
    ap.add_argument("--verdict-json", default=None)
    args = ap.parse_args()

    if args.merge:
        merge(args.k, args.merge, args.verdict_json)
        return

    if args.shard is not None:
        if not 0 <= args.shard < args.shards:
            raise SystemExit(f"шард {args.shard} вне 0..{args.shards-1}")
        i0 = args.shard * len(LS) // args.shards
        i1 = (args.shard + 1) * len(LS) // args.shards
        ls = LS[i0:i1]
    else:
        i0, i1, ls = 0, len(LS), LS

    M.set_h0(M.bg_h(M.Bg(str(Path(M.RUN) / args.bg))))
    d = np.load(PROFILE)
    chi = d[f"chi_{args.k}"]
    phiw = d[f"phiw_{args.k}"]
    chi_rec = float(d[f"chirec_{args.k}"])
    k_h0 = args.k / M.h0()
    pulse(f"k={args.k}: chi_rec={chi_rec:.6f}, узлов {len(chi)}, "
          f"k={k_h0:.1f} H0, x_max={k_h0*chi_rec:.0f}; l={int(ls[0])}"
          f"..{int(ls[-1])} ({len(ls)} шт)")
    pulse(f"версии: {VERSIONS}")

    cache = None
    if args.shard is None:
        cache = HERE / f"g0_ref_k{args.k}_n200k_nlog{N_LOG_REF}.npz"
    ref = projection(chi, phiw, k_h0, chi_rec, N_REF, N_LOG_REF, ls, cache)
    pulse("n=200000 готово")
    a = projection(chi, phiw, k_h0, chi_rec, N_A, N_LOG, ls)
    pulse("n=10000 готово")
    b = projection(chi, phiw, k_h0, chi_rec, N_B, N_LOG, ls)
    pulse("n=15000 готово")

    if args.shard_out:
        th, proj, cmb = code_hashes()
        out = Path(args.shard_out)
        tmp = out.with_name(out.name + ".tmp")
        with open(tmp, "wb") as stream:
            np.savez(stream, ls=ls, ref=ref, a=a, b=b,
                     i0=np.array(i0), i1=np.array(i1),
                     k=np.array(args.k), n_ref=np.array(N_REF),
                     n_log_ref=np.array(N_LOG_REF),
                     proj_sha256=np.array(proj), cmb_sha256=np.array(cmb),
                     profile_sha256=np.array(profile_sha256()),
                     versions=np.array(VERSIONS))
            stream.flush()
        tmp.replace(out)
        pulse(f"срез {args.shard}/{args.shards}: {out.name} "
              f"({out.stat().st_size/1024:.1f} КБ)")
        return

    report(args.k, ref, a, b)


if __name__ == "__main__":
    main()
