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
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M

T0 = time.time()
HERE = Path(__file__).resolve().parent
LS = np.arange(2, 2709)
BLOCK = 24
N_LOG = 400
N_LOG_REF = 2000


def pulse(msg):
    print(f"[пульс {time.time()-T0:7.1f} с] {msg}", flush=True)


def save_cache(path, ref, done):
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as stream:
        np.savez(stream, ref=ref, done=np.array(done), ls=LS)
        stream.flush()
    tmp.replace(path)


def projection(chi, phiw, k, chi_rec, n, n_log, cache=None):
    ref = np.zeros(len(LS))
    done = 0
    if cache is not None and cache.exists():
        with np.load(cache) as d:
            ref[:] = d["ref"]
            done = int(d["done"])
        pulse(f"кэш {cache.name}: готово {done}/{len(LS)} l")
    for start in range(done, len(LS), BLOCK):
        part = LS[start:start + BLOCK]
        ref[start:start + len(part)] = M.weyl_from_profile(
            chi, phiw, part, k, chi_rec, n_uniform=n, n_log=n_log, chunk=8)
        if cache is not None:
            save_cache(cache, ref, start + len(part))
        pulse(f"n={n}, n_log={n_log}: l до {int(part[-1])}, "
              f"max|Delta|={np.max(np.abs(ref[:start+len(part)])):.3e}")
    return ref


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=float, default=0.3, help="k в Мпк^-1")
    ap.add_argument("--bg", default="cmb_bg_stage1_planck.npz")
    args = ap.parse_args()

    M.set_h0(M.bg_h(M.Bg(str(Path(M.RUN) / args.bg))))
    d = np.load(HERE / "weyl_profile_k02_k03_20261213.npz")
    chi = d[f"chi_{args.k}"]
    phiw = d[f"phiw_{args.k}"]
    chi_rec = float(d[f"chirec_{args.k}"])
    k_h0 = args.k / M.h0()
    pulse(f"k={args.k}: chi_rec={chi_rec:.6f}, узлов {len(chi)}, "
          f"k={k_h0:.1f} H0, x_max={k_h0*chi_rec:.0f}")

    ref = projection(chi, phiw, k_h0, chi_rec, 200000, N_LOG_REF,
                     cache=HERE / f"g0_ref_k{args.k}_n200k_nlog{N_LOG_REF}.npz")
    m = np.max(np.abs(ref))
    pulse(f"референс готов: max|Delta_ref|={m:.6e}")

    a = projection(chi, phiw, k_h0, chi_rec, 10000, N_LOG)
    pulse("n=10000 готово")
    b = projection(chi, phiw, k_h0, chi_rec, 15000, N_LOG)
    pulse("n=15000 готово")

    ea = np.abs(a - ref) / m
    eb = np.abs(b - ref) / m
    eab = np.abs(a - b) / m
    ja, jb, jab = np.argmax(ea), np.argmax(eb), np.argmax(eab)
    print(f"k={args.k}: max|Delta_ref|={m:.6e}")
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


if __name__ == "__main__":
    main()
