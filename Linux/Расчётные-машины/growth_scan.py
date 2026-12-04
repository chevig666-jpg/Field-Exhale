"""Рост по сетке масс при dc = 0: chi2(fσ8) и сравнение с BAO.

    python growth_scan.py 0.6,0.9,1.2,1.6

Для каждой массы: узел солвера -> E(a) -> chi2(fσ8, 22 точки).
База -- LCDM с тем же Omega_m, что у семьи (0.300), и с лучшим 0.2975.

Смысл: BAO и рост -- разные наблюдаемые. Если семья выигрывает по BAO и
одновременно не проигрывает по росту, это согласованный сигнал. Если выигрыш
есть только в одном бине BAO, а рост молчит -- это шум.
"""
import json
import sys
import time

import os
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import growth as G
import solver as S

CHI2_LCDM_BAO = 10.271041002504656
OUT = "/tmp/opencode/run/growth_scan.json"


def main():
    masses = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 \
        else [0.6, 0.9, 1.2, 1.6]

    print("база LCDM:")
    base = {}
    for om in (0.2975, 0.300):
        c2, A, n = G.chi2_fsigma8(G.e_of_a_lcdm(om), om)
        base[om] = (c2, A)
        print(f"  Om={om:.4f}: chi2_growth={c2:.3f}  sigma8={A:.4f}")

    rows = []
    print(f"\n  {'m':>5} {'w_eff0':>8} {'chi2_growth':>11} {'sigma8':>7} "
          f"{'dchi2 к LCDM':>13}")
    for m in masses:
        t = time.time()
        r = S.node(m, 0.0, "B")
        c2, A, n = G.chi2_fsigma8(G.e_of_a_family(r), 0.30)
        d = c2 - base[0.300][0]
        rows.append(dict(m=m, weff0=r["weff0"], chi2=c2, sigma8=A,
                         dchi2_vs_om300=d, dchi2_vs_best=c2 - base[0.2975][0]))
        print(f"  {m:>5.2f} {r['weff0']:>+8.4f} {c2:>11.3f} {A:>7.4f} "
              f"{d:>+13.3f}  {time.time()-t:.0f}s", flush=True)

    json.dump(dict(base={str(k): v for k, v in base.items()}, rows=rows),
              open(OUT, "w"), indent=1)
    print(f"\nсохранено: {OUT}")


if __name__ == "__main__":
    main()
