"""G4 на одной точке + проверка независимости проекции от lmax.

Берёт строку эталонного чекпоинта (по умолчанию индекс 393, k = 0.02),
пересчитывает её тем же путём, что и продакшн (`cmb11b_cl.compute_one`),
но при lmax = 2708, и сравнивает первые lmax_old-1 столбцов.

Два вопроса одним прогоном:
  * G4-numeric: r_i = max|TH_new - TH_ref| / max|TH_ref| против порогов;
  * lmax-инвариантность проекции: если r_i <= 1e-6, то переход
    2508 -> 2708 не меняет уже посчитанное, и G4-meta можно сравнивать
    на общем блоке столбцов (поправка v1.2).

Печатает пульс: solve на k=0.02 идёт ~35 с на телефоне.
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import cmb11b as M  # noqa: E402
import cmb11b_cl as C  # noqa: E402

T0 = time.monotonic()


def pulse(tag):
    print(f"[пульс {time.monotonic() - T0:7.1f} с] {tag}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="cmb11b_checkpoint_family_l2508_20261212.npz")
    ap.add_argument("--index", type=int, default=393)
    ap.add_argument("--lmax", type=int, default=2708)
    ap.add_argument("--bg-tag", default="family_m09_dc006_ai1e8")
    ap.add_argument("--physical-bg", action="store_true", default=True)
    ap.add_argument("--n-uniform", type=int, default=10000)
    ap.add_argument("--a-tc", type=float, default=1.0 / 20001.0)
    ap.add_argument("--a-start", type=float, default=1e-6)
    args = ap.parse_args()

    ref = Path(M.RUN) / args.ref
    with np.load(ref) as d:
        ks = d["ks"]
        TH_ref = d["TH"][args.index]
        lmax_old = int(d["lmax"])
        done = d["done"].astype(bool)
        if not done[args.index]:
            raise SystemExit(f"index {args.index} is not done in {ref}")
        print(f"эталон: {ref.name}, lmax_old={lmax_old}, "
              f"строка {args.index}: k={ks[args.index]:.6g} Mpc^-1, "
              f"max|TH|={np.max(np.abs(TH_ref)):.4e}", flush=True)

    N = M.make_grid()
    C.initialize_worker(args.bg_tag, N, args.n_uniform, "LSODA",
                        args.a_tc, args.physical_bg, args.a_start)
    pulse(f"фон {args.bg_tag}: h={M.h0():.6f}, точек {len(N)}")
    item = (args.index, float(ks[args.index]), args.lmax)
    (i, theta, e_red, phi, n_tc, n_full,
     elapsed) = C.compute_one(item)
    pulse(f"compute_one: {elapsed:.1f} с, nfev_tc={n_tc}, nfev_full={n_full}")

    n = lmax_old - 1
    dTH = np.max(np.abs(theta[:n] - TH_ref))
    r = dTH / np.max(np.abs(TH_ref))
    print(f"\nG4-numeric: r_i = max|ΔTH|/max|TH_ref| = {r:.3e} "
          f"(порог 1e-6 PASS, 1e-4 FLAG), {n} столбцов", flush=True)
    print(f"  max|ΔTH| = {dTH:.3e}; столбец при max|Δ|: "
          f"{int(np.argmax(np.abs(theta[:n] - TH_ref))) + 2}", flush=True)
    print(f"  хвост l >= {n}: max|TH| = {np.max(np.abs(theta[n:])):.3e}",
          flush=True)
    print(f"PH: max|PH| = {np.max(np.abs(phi)):.4e}, ненулевых столбцов "
          f"{int(np.any(phi != 0.0, axis=0).sum())} из {len(phi)}", flush=True)
    print(f"EH: max|EH| = {np.max(np.abs(e_red)):.4e}", flush=True)
    print(f"время: {elapsed:.1f} с", flush=True)
    print("вердикт:", "PASS" if r <= 1e-6 else
          ("FLAG" if r <= 1e-4 else "FAIL"), flush=True)


if __name__ == "__main__":
    main()
