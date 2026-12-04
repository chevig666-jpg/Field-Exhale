"""Сетка (m, dc, ветвь) с chi2 по DESI DR2 -- замена MCMC.

Каждый узел: solver.node(m, dc, branch) -> E(a) -> chi2 по 13 компонентам.
Результат пишется в JSON ПОСЛЕ КАЖДОГО узла: обрыв (или падение отдельного
узла) не теряет посчитанное. Повторный запуск досчитывает недостающее.

    python grid_mdc.py --m 0.6,0.9,1.2,1.6 --dc 0,0.03,0.06,0.1

Ветви: при dc = 0 считается только B (A -- зеркало, проверяется отдельно),
при dc != 0 -- обе.
"""
import argparse
import json
import math
import os
import sys
import time

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import profile_m as P
import solver as S

CHI2_LCDM = 10.271041002504656
OUT_DEFAULT = "/tmp/opencode/run/grid_mdc.json"


def load(path):
    if os.path.exists(path):
        return json.load(open(path))
    return []


def save(path, rows):
    tmp = path + ".tmp"
    json.dump(rows, open(tmp, "w"), indent=1)
    os.replace(tmp, path)


def key(m, dc, br):
    return (round(m, 6), round(dc, 6), br)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", default="0.6,0.9,1.2,1.6")
    ap.add_argument("--dc", default="0,0.03,0.06,0.1")
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()

    grid_m = [float(x) for x in a.m.split(",")]
    grid_dc = [float(x) for x in a.dc.split(",")]

    z, val, qty, cov = P.load_desi()
    rows = load(a.out)
    done = {key(r["m"], r["dc"], r["branch"]) for r in rows}

    todo = []
    for m in grid_m:
        for dc in grid_dc:
            brs = ("B",) if dc == 0.0 else ("B", "A")
            for br in brs:
                if key(m, dc, br) not in done:
                    todo.append((m, dc, br))

    print(f"всего узлов: {len(todo)} (уже есть {len(done)})")
    print(f"  {'m':>5} {'dc':>5} {'br':>3} {'w_eff0':>8} {'x0':>8} "
          f"{'chi2':>8} {'dchi2':>8} {'R0':>8}  t")
    t_all = time.time()
    for i, (m, dc, br) in enumerate(todo, 1):
        t = time.time()
        try:
            r = S.node(m, dc, br)
            c2, A = P.chi2_family(r, z, val, qty, cov)
            rec = dict(m=m, dc=dc, branch=br, chi2=c2, A=A,
                       weff0=r["weff0"], x0=r["x0_sqrt6"], phi_i=r["phi_i"],
                       R0=r["R0"], roots=r["roots"], frac_b=r["frac_b"],
                       om_c0=r["om_c0"], closure=r["closure_drift"],
                       ok=True)
        except Exception as e:
            rec = dict(m=m, dc=dc, branch=br, ok=False, error=str(e)[:200])
            print(f"  {m:>5.2f} {dc:>5.2f} {br:>3}  ОШИБКА: {str(e)[:70]}")
        rows.append(rec)
        save(a.out, rows)
        if rec["ok"]:
            print(f"  {m:>5.2f} {dc:>5.2f} {br:>3} {rec['weff0']:>+8.4f} "
                  f"{rec['x0']:>+8.4f} {rec['chi2']:>8.3f} "
                  f"{rec['chi2']-CHI2_LCDM:>+8.3f} {rec['R0']:>8.5f}  "
                  f"{time.time()-t:.0f}s  [{i}/{len(todo)}]", flush=True)

    ok = [r for r in rows if r.get("ok")]
    print(f"\nготово: {len(ok)} узлов за {(time.time()-t_all)/60:.1f} мин")
    if ok:
        best = min(ok, key=lambda r: r["chi2"])
        print(f"лучший узел: m={best['m']} dc={best['dc']} ветвь {best['branch']} "
              f"chi2={best['chi2']:.3f} dchi2={best['chi2']-CHI2_LCDM:+.3f}")
    bad = [r for r in rows if not r.get("ok")]
    if bad:
        print(f"неудачных узлов: {len(bad)}")


if __name__ == "__main__":
    main()
