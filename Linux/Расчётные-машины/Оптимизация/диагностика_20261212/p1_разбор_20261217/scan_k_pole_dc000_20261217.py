"""Полный скан k_pole(a) = sqrt(3)*H_conf*|x| dc000-фона (17.12.2026).

Выводит диапазон, знак x, пересечения с 2267 строками сетки k и
контрольные строки.  Запуск из Linux/Расчётные-машины/Оптимизация.
"""
import hashlib
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
OPT = HERE.parents[2]
D = OPT.parents[1] / "Данные-КМВ"
bg_path = D / "cmb_bg_family_m09_dc000_ai1e8.npz"
ks = np.load(OPT / "grid_step1_khybrid_lowk_k03_2267.npy")
g = np.load(bg_path, allow_pickle=True)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


a = np.asarray(g["a"], float)
x = np.asarray(g["x"], float)
Hc = np.asarray(g["H_conf"], float)
kp = np.sqrt(3.0) * Hc * np.abs(x)
print("file", bg_path.name, "size", bg_path.stat().st_size, "sha256", sha(bg_path))
print("grid", len(ks), "k_min", float(ks.min()), "k_max", float(ks.max()),
      "sha256", sha(OPT / "grid_step1_khybrid_lowk_k03_2267.npy"))
print("a", len(a), "a_min", float(a.min()), "a_max", float(a.max()))
print("x_range", float(x.min()), float(x.max()))
sign_changes = int(np.sum(x[:-1] * x[1:] < 0))
print("x_sign_changes", sign_changes)
ip = int(kp.argmin())
im = int(kp.argmax())
print("k_pole_min", float(kp.min()), "at a", float(a[ip]))
print("k_pole_max", float(kp.max()), "at a", float(a[im]))
print("k_pole_at_a1", float(kp[-1]))
for i in [0, 1, 40, 80, 86, 87, 88, 89, 90, 100, 1133, 2000, 2266]:
    k = float(ks[i])
    diff = kp - k
    crossings = np.flatnonzero(diff[:-1] * diff[1:] < 0)
    exact = np.flatnonzero(diff == 0)
    print(f"idx={i} k={k:.9e} crossings={len(crossings)} exact={len(exact)}")
    for c in crossings:
        # linear interpolation in a for print only
        ac = a[c] + (k - kp[c]) * (a[c + 1] - a[c]) / (kp[c + 1] - kp[c])
        print(f"  a_cross~{ac:.9g} (between a={a[c]:.9g} and {a[c+1]:.9g})")

counts = np.zeros(len(ks), int)
first_cross = []
for i, k in enumerate(ks):
    s = kp - k
    c = np.flatnonzero((s[:-1] == 0) | (s[:-1] * s[1:] < 0))
    counts[i] = len(c)
    first_cross.append(float(a[c[0]]) if len(c) else np.nan)
print("rows_total", len(ks), "rows_crossed", int(np.sum(counts > 0)),
      "crossings_sum", int(counts.sum()),
      "uniquidx", int(np.all(counts == 1)))
print("rows_not_crossed", np.flatnonzero(counts == 0).tolist()[:20])
print("rows_multi", np.flatnonzero(counts > 1).tolist()[:20])
for i in [0, 1133, 2266]:
    print("row_first_cross", i, float(first_cross[i]))
