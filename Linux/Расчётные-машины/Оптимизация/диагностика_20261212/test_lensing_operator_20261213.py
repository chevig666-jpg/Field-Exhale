"""Проверка оператора линзирования CAMB (camb.correlations.lensed_cls).

Вход: нелинзенные C_l CAMB (до Max_l = lmax+200) + C_L^phiphi CAMB.
Выход должен совпасть с линзенным спектром CAMB (DoLensing=True,
AccuracyBoost=2, как в cmb11b_cl.camb_cl).  Это проверяет только оператор
и единицы, не нашу физику: если сходится, G1/G2 дальше проверяют
исключительно Weyl-перенос.

Печатает пульс: скрипт идёт минуты.
"""
import time
import numpy as np
import camb
from camb.correlations import lensed_cls

T0 = time.monotonic()


def pulse(tag):
    print(f"  [{tag}] {time.monotonic() - T0:.1f} s", flush=True)


LMAX = 2508
p = camb.CAMBparams()
p.set_cosmology(H0=68.90, ombh2=0.02237, omch2=0.1200, omk=0.0,
                tau=0.054, mnu=0.0, num_massive_neutrinos=0)
p.set_for_lmax(LMAX, lens_potential_accuracy=2)
p.set_accuracy(AccuracyBoost=2.0)
p.Accuracy.BessIntBoost = 10.0
p.DoLensing = True
from camb.initialpower import InitialPowerLaw
p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
res = camb.get_results(p)
pulse("camb run")
nl = res.Params.max_l
print("max_l =", nl, "lens_output_margin =",
      res.Params.lens_output_margin, flush=True)

unl = res.get_unlensed_scalar_cls(lmax=nl, CMB_unit="muK", raw_cl=True)
len_ = res.get_lensed_scalar_cls(lmax=LMAX, CMB_unit="muK", raw_cl=True)
phi = res.get_lens_potential_cls(lmax=nl, raw_cl=True)[:, 0]
print("unl", unl.shape, "lensed", len_.shape, "phi", phi.shape, flush=True)

ls = np.arange(nl + 1, dtype=float)
fac = ls * (ls + 1.0) / (2.0 * np.pi)
cls = np.zeros((nl + 1, 4))
cls[:, :4] = unl[:, :4] * fac[:, None]
clpp = phi * (ls * (ls + 1.0))**2 / (2.0 * np.pi)
pulse("packed")

lmax_conv = min(8000, nl - 200 + 50 + int(np.ceil((0.45 * (nl - 200) + 400.0) * 2.0)))
print("lmax_conv =", lmax_conv, flush=True)
out = lensed_cls(cls, clpp, lmax=lmax_conv, lmax_lensed=LMAX,
                 sampling_factor=2.8, theta_max=np.pi / 16.0,
                 use_lensing_template=True, low_l_ee_taper=True)
pulse("lensed_cls")

nout = len(out)
faco = fac[:nout]
for it, name in enumerate(["TT", "EE", "TE"]):
    ours = out[:, it] / faco
    ref = len_[:nout, it]
    unl0 = unl[:nout, it]
    dcl = ours - unl0
    dref = ref - unl0
    denom = np.abs(unl0)
    for lo in (500, 1000, 2000):
        sel = slice(lo, nout)
        rel = np.max(np.abs(dcl[sel] - dref[sel]) / denom[sel])
        print(f"  {name} l>={lo}: max|Δincr|/C_unl = {rel:.3e}", flush=True)
pulse("done")
