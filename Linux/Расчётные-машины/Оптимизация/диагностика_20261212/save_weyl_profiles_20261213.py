"""Сохранить профили Phi_W(chi) для k=0.02 и 0.3 (Планк-фон).

Нужны, чтобы отлаживать квадратуру weyl_from_profile без повторного
дорогого solve.  Решатель не трогаем: только solve_k + source_grid.
"""
import sys
import time
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cmb11b as M

T0 = time.time()


def pulse(msg):
    print(f"[пульс {time.time()-T0:7.1f} с] {msg}", flush=True)


out = Path(__file__).resolve().parent / "weyl_profile_k02_k03_20261213.npz"
bg = M.Bg(str(Path(M.RUN) / "cmb_bg_stage1_planck.npz"))
M.set_h0(M.bg_h(bg))
N = M.make_grid()
pulse(f"сетка {len(N)} точек, h0={M.h0():.6e}")

store = {}
for k_mpc in (0.02, 0.3):
    k = k_mpc / M.h0()
    t = time.time()
    pulse(f"k={k_mpc}: solve начат")
    Y = M.solve_k(k, bg, N)
    pulse(f"k={k_mpc}: solve {time.time()-t:.1f} с, source")
    s = M.source_grid(k, Y, bg, N)
    chi = s["eta0"] - np.asarray(s["eta"])
    g = np.asarray(s["g"])
    irec = int(np.argmax(g))
    chi_rec = float(chi[irec])
    order = np.argsort(chi)
    phi_w = 0.5 * (np.asarray(s["Phi"]) + np.asarray(s["Psi"]))
    store[f"chi_{k_mpc}"] = chi[order]
    store[f"phiw_{k_mpc}"] = phi_w[order]
    store[f"a_{k_mpc}"] = np.exp(np.asarray(s["N"]))[order]
    store[f"g_{k_mpc}"] = g[order]
    store[f"chirec_{k_mpc}"] = np.array(chi_rec)
    pulse(f"k={k_mpc}: всего {time.time()-t:.1f} с; "
          f"chi_rec={chi_rec:.6f}, max|Phi_W|={np.max(np.abs(phi_w)):.4e}, "
          f"Phi_W(rec)={phi_w[irec]:.4e}")

np.savez(out, **store)
pulse(f"сохранено {out} ({out.stat().st_size/1024:.1f} КБ)")
