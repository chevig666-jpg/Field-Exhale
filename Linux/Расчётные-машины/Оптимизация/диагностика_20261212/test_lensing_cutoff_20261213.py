"""Цена обрезания входа свёртки: cut = lmax прогона vs cut = Max_l CAMB.

Ворота G1 требуют |ΔC_l^наш − ΔC_l^CAMB|/C_l^unl <= 0.2% при l >= 500.
Приращение ΔC_l берётся из свёртки unlensed C_l и C_L^phiphi; если обрезать
вход на l = 2508, вклад l' > 2508 теряется и приращение уезжает на 0.4-1.1%
(измерено 13.12.2026).  Здесь сравниваются три варианта входа:

  cut=2708  — как у CAMB (Max_l = lmax + 200) плюс шаблон CAMB выше;
  cut=2508  — lmax прогона без запаса;
  cut=2551  — lmax + 43 (запас на выходные массивы CAMB).

Печатает ошибку приращения относительно линзированного CAMB и время/RSS.
"""
import argparse
import resource
import sys
import time

import numpy as np

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
import cmb11b as M  # noqa: E402
import cmb11b_cl as C  # noqa: E402

T0 = time.monotonic()


def pulse(tag):
    print(f"[пульс {time.monotonic() - T0:7.1f} с] {tag}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bg", default="cmb_bg_family_m09_dc006_ai1e8.npz")
    ap.add_argument("--lmax-out", type=int, default=2508)
    ap.add_argument("--cuts", type=int, nargs="+", default=[2508, 2551, 2708])
    args = ap.parse_args()

    bg = M.Bg(str(__import__("pathlib").Path(M.RUN) / args.bg))
    M.set_h0(M.bg_h(bg))
    import camb
    max_l = args.lmax_out + 200
    p = C._camb_params(bg, args.lmax_out, lensing=True)
    res = camb.get_results(p)
    unl = res.get_unlensed_scalar_cls(lmax=max_l, CMB_unit="muK", raw_cl=True)
    ref = res.get_lensed_scalar_cls(lmax=args.lmax_out, CMB_unit="muK",
                                    raw_cl=True)
    phi = res.get_lens_potential_cls(lmax=max_l, raw_cl=True)[:, 0]
    pulse(f"CAMB: Max_l={max_l}, max_l={res.Params.max_l}")

    from camb.correlations import lensed_cls
    lsm = np.arange(max_l + 1, dtype=float)
    fac = lsm * (lsm + 1.0) / (2.0 * np.pi)
    lmax_conv = int(min(8000, args.lmax_out + 50
                        + np.ceil((0.45 * args.lmax_out + 400.0) * 2.0)))
    ls = np.arange(2, args.lmax_out + 1)
    u = unl[2:args.lmax_out + 1]
    dre = ref[2:args.lmax_out + 1] - u
    g1 = ls >= 500

    print(f"\nCAMB: Max_l={max_l}, lmax_conv={lmax_conv}, "
          f"lmax_lensed={args.lmax_out}", flush=True)
    for cut in args.cuts:
        cls_in = np.zeros((cut + 1, 4))
        clpp = np.zeros(cut + 1)
        cls_in[2:, 0] = unl[2:cut + 1, 0] * fac[2:cut + 1]
        cls_in[2:, 1] = unl[2:cut + 1, 1] * fac[2:cut + 1]
        cls_in[2:, 3] = unl[2:cut + 1, 3] * fac[2:cut + 1]
        clpp[2:] = (lsm[2:cut + 1] * (lsm[2:cut + 1] + 1.0))**2 \
            * phi[2:cut + 1] / (2.0 * np.pi)
        t = time.monotonic()
        out = lensed_cls(cls_in, clpp, lmax=lmax_conv,
                         lmax_lensed=args.lmax_out, sampling_factor=2.8,
                         theta_max=np.pi / 16.0,
                         use_lensing_template=True, low_l_ee_taper=True)
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
        fo = fac[2:args.lmax_out + 1]
        for it, name in ((0, "TT"), (1, "EE"), (3, "TE")):
            d = out[2:args.lmax_out + 1, it] / fo - u[:, it]
            err = np.max(np.abs(d[g1] - dre[:, it][g1]) / np.abs(u[g1, it]))
            extra = (f"  max|Δ|/max|Δref|="
                     f"{np.max(np.abs(d - dre[:, it])) / np.max(np.abs(dre[:, it])):.4%}"
                     if it == 3 else "")
            print(f"cut={cut:4d} {name}: G1 err = {err:.4%}{extra}",
                  flush=True)
        pulse(f"cut={cut}: свёртка {time.monotonic() - t:.1f} с, "
              f"пик RSS {rss:.0f} МБ")


if __name__ == "__main__":
    main()
