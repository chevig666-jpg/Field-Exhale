"""Пик RSS и время solve_k на высоких k (13.12.2026).

Зачем: прогон на 6 воркерах убивается на высоких k («Real-time signal 1»).
Гипотеза: Radau в scipy хранит все внутренние шаги (ndim x nsteps), и при
k = 0,26 пик памяти ~1 ГБ на воркер, то есть 6 воркеров не влезают в
доступные 3 ГБ.

Меряет ru_maxrss после каждой точки (монотонно растёт, поэтому печатается
и накопленный пик) и время. Запускать без параллельной нагрузки.
"""
import os
import resource
import sys
import threading
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

import cmb11b as M  # noqa: E402

T0 = time.time()


def heartbeat(every=60.0):
    """Печатает пульс, чтобы прогон не выглядел зависшим.

    Три прошлых запуска умерли от SIGRTMIN (bash: «Real-time signal 1»)
    ровно в длинных участках без вывода; производственный раннер пульс
    печатает и не умирал. Проверяем гипотезу «убивают за тишину».
    """
    while True:
        time.sleep(every)
        cpu = resource.getrusage(resource.RUSAGE_SELF).ru_utime
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
        print(f"  [пульс] wall={time.time()-T0:6.0f}s cpu={cpu:6.0f}s peakRSS={rss:5.0f}MB", flush=True)


threading.Thread(target=heartbeat, daemon=True).start()

M.A_TC = 4.999750012499375e-05
M.A_START = 1e-6
M.LMAX = 120

b = M.Bg("/root/Field-Exhale/Linux/Данные-КМВ/cmb_bg_family_m09_dc006_ai1e8.npz")
M.set_h0(M.bg_h(b))
grid = np.load(os.path.join(ROOT, "grid_step1_khybrid_lowk_k03_2267.npy"))

for i in [int(x) for x in sys.argv[1:]] or [1200, 1600, 2000, 2266]:
    k = float(grid[i]) / M.h0()
    t = time.time()
    Y = M.solve_k(k, b)
    dt = time.time() - t
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
    print(
        f"i={i:4d} k={float(grid[i]):.5f} solve={dt:6.1f}s "
        f"peakRSS={peak:6.0f}MB Y={Y.nbytes/1e6:5.1f}MB",
        flush=True,
    )
    del Y
