"""DESI DR2 BAO: точная таблица + эталонный LambdaCDM-контроль.

Читает официальные файлы CobayaSampler/bao_data/desi_bao_dr2:
    desi_gaussian_bao_ALL_GCcomb_mean.txt   (13 компонент)
    desi_gaussian_bao_ALL_GCcomb_cov.txt    (13x13, в ТОМ ЖЕ порядке)

ВАЖНО: порядок строк в файле НЕ однороден. У Lyalpha пара идёт (DH, DM),
у остальных -- (DM, DH). Поэтому модель строится по строкам файла, а не по
списку bin'ов: перепутать порядок -- значит молча получить неверный chi2.

Печатает: chi2_min, Omega_m, c/(H0 rd), pulls, и матрицу корреляций блоков.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
import os

DIR = os.path.dirname(os.path.abspath(__file__))

MEAN = os.path.join(DIR, "desi_dr2", "desi_gaussian_bao_ALL_GCcomb_mean.txt")
COV = os.path.join(DIR, "desi_dr2", "desi_gaussian_bao_ALL_GCcomb_cov.txt")

C_KMS = 299792.458
OR_H2 = 2.469e-5 * (2.7255 / 2.7) ** 4      # Omega_r h^2


def load():
    z, val, qty = [], [], []
    for line in open(MEAN):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a, b, c = line.split()
        z.append(float(a)); val.append(float(b)); qty.append(c)
    cov = np.loadtxt(COV)
    return np.array(z), np.array(val), qty, cov


def e2(z, om):
    return om * (1 + z) ** 3 + OR_H2 + (1 - om - OR_H2)


def chi2(theta, z, val, qty, cov):
    om, A = theta                     # A = c/(H0 rd), размерность: безразмерная
    if not (0.15 < om < 0.6) or not (25.0 < A < 36.0):
        return 1e30
    pred = []
    for zi, q in zip(z, qty):
        dm = A * quad(lambda x: 1.0 / np.sqrt(e2(x, om)), 0.0, zi, limit=200)[0]
        dh = A / np.sqrt(e2(zi, om))
        if q == "DM_over_rs":
            pred.append(dm)
        elif q == "DH_over_rs":
            pred.append(dh)
        elif q == "DV_over_rs":
            pred.append((zi * dm * dm * dh) ** (1.0 / 3.0))
        else:
            raise ValueError(q)
    r = np.array(pred) - val
    return float(r @ np.linalg.solve(cov, r))


def main():
    z, val, qty, cov = load()
    print(f"компонент: {len(val)}   ковариация: {cov.shape}   det = {np.linalg.det(cov):.3e}")
    print(f"наибольшая корреляция вне диагонали: "
          f"{np.max(np.abs(cov - np.diag(np.diag(cov))) / np.sqrt(np.outer(np.diag(cov), np.diag(cov)))):.3f}")

    print("\nофициальная таблица DESI DR2 (как в файле):")
    print(f"  {'i':>2} {'z_eff':>7} {'величина':>12} {'значение':>12} {'sigma':>8}")
    for i, (zi, v, q) in enumerate(zip(z, val, qty)):
        print(f"  {i:>2} {zi:>7.3f} {q:>12} {v:>12.5f} {np.sqrt(cov[i, i]):>8.4f}")

    best = minimize(chi2, [0.30, 30.0], args=(z, val, qty, cov),
                    method="Nelder-Mead",
                    options=dict(xatol=1e-6, fatol=1e-10, maxiter=20000))
    om, A = best.x
    print(f"\nLambdaCDM-контроль (13 точек, 2 параметра, dof = {len(val)-2}):")
    print(f"  chi2_min = {best.fun:.4f}")
    print(f"  chi2/dof = {best.fun/(len(val)-2):.3f}")
    print(f"  Omega_m  = {om:.4f}")
    print(f"  c/(H0 rd) = {A:.4f}   (H0 rd = {C_KMS/A:.1f} km/s)")

    # pulls
    pred = []
    for zi, q in zip(z, qty):
        dm = A * quad(lambda x: 1.0 / np.sqrt(e2(x, om)), 0.0, zi, limit=200)[0]
        dh = A / np.sqrt(e2(zi, om))
        pred.append(dm if q == "DM_over_rs" else dh if q == "DH_over_rs"
                    else (zi * dm * dm * dh) ** (1.0 / 3.0))
    pred = np.array(pred)
    sig = np.sqrt(np.diag(cov))
    print(f"\n  {'z':>7} {'величина':>12} {'модель':>10} {'данные':>10} {'pull':>7}")
    for zi, q, p, v, s in zip(z, qty, pred, val, sig):
        print(f"  {zi:>7.3f} {q:>12} {p:>10.4f} {v:>10.4f} {(p-v)/s:>+7.2f}")


if __name__ == "__main__":
    main()
