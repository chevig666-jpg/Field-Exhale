"""Проверка точного шаблона jac_pattern_family против плотного якобиана.

Для dc=0 и dc=0,06, LMAX=120/400/1024, k=0,00209/0,3/2,5 Мпк^-1 и
t = ln(1e-6), ln(1/20001), -8, -4, -1, 0 печатает число ненулевых,
выходящих за шаблон, и max|J_явн - J_плотн|.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
OPT = HERE.parents[2]
sys.path.insert(0, str(OPT))
import cmb11b as M  # noqa: E402

ROOT = HERE.parents[5]


def main() -> int:
    bad = 0
    for tag in ["family_m09_dc000_ai1e8", "family_m09_dc006_ai1e8"]:
        b = M.Bg(str(ROOT / "Linux/Данные-КМВ" / f"cmb_bg_{tag}.npz"))
        M.set_h0(M.bg_h(b))
        M.A_TC = 1.0 / 20001.0
        M.A_START = 1e-6
        for lmax, k_mpc in [(120, 0.0020897495480133904), (120, 0.3),
                            (400, 0.3), (1024, 2.5)]:
            M.LMAX = lmax
            k = k_mpc / M.h0()
            pat = M.jac_pattern_family(M.LMAX)
            jac = M.make_sparse_family_jac(k, b, pat)
            n = pat.shape[0]
            groups = int(M._column_groups(pat).max()) + 1
            for t in [np.log(1e-6), np.log(1.0 / 20001.0), -8.0,
                      -4.0, -1.0, 0.0]:
                Je = jac(t, np.zeros(n)).toarray()
                f0 = M.rhs_full_fam(t, np.zeros(n), k, b)
                Jd = np.zeros((n, n))
                for j in range(n):
                    e = np.zeros(n)
                    e[j] = 1.0
                    Jd[:, j] = M.rhs_full_fam(t, e, k, b) - f0
                diff = float(np.max(np.abs(Je - Jd)))
                scale = max(float(np.max(np.abs(Jd))), 1e-300)
                nnz = int(np.count_nonzero(Jd))
                print(f"{tag} L={lmax} k={k_mpc} t={t:.6f} "
                      f"pat_nnz={pat.nnz} groups={groups} "
                      f"true_nnz={nnz} maxdiff={diff:.3e} "
                      f"rel={diff / scale:.3e}", flush=True)
                if diff != 0.0:
                    bad += 1
    print(f"bad={bad}", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
