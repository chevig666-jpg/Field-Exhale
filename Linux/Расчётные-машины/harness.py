"""Валидационный харнесс (модуль 9). `KANON.md` §6, машина 9.

Зачем. Пять раз за 02.12.2026 одна и та же ошибка повторялась вручную:
величина, посчитанная в одной конфигурации, переживала смену конфигурации
(§10.1, §4.1, §4.3). Харнесс ловит её автоматически и не даёт модулям
разъехаться.

Три уровня:

    python harness.py          # быстрый: данные, ΛCDM, рост          ~30 с
    python harness.py --full   # + солвер: R(0), замыкание, сплит     ~5 мин
    python harness.py --slow   # + контроль joint_cmb и Planck        ~15 мин

Код возврата: 0 — все проверки прошли, 1 — есть провал. Пишет
`/tmp/opencode/run/harness.json` со всеми значениями, чтобы провал можно было
разбирать, а не вспоминать.

ПРАВИЛО: каждая проверка сама выставляет глобалы `solver.OPHI0`/`solver.OB0`
и после себя их восстанавливает. Иначе следующая проверка унаследует чужой фон
— ровно та ошибка, от которой харнесс и защищает.
"""
from __future__ import annotations

import json
import math
import sys
import time
import traceback

import numpy as np

import growth as G
import profile_m as P
import solver as S

C_KMS = 299792.458
RD = 147.09
CHI2_LCDM_BAO = 10.27104
OM_LCDM_BAO = 0.2975
A_LCDM_BAO = 29.5246
R0_TARGET = 3.0
CLOSURE_MAX = 1e-10
OUT = "/tmp/opencode/run/harness.json"

results = []


def check(name, fn, tol=None, note=""):
    t0 = time.time()
    try:
        got, exp, ok = fn()
        status = "PASS" if ok else "FAIL"
    except Exception as e:
        got, exp, status = None, None, "ERROR"
        note = (note + " | " + str(e)[:120]).strip(" |")
        traceback.print_exc(limit=2)
    dt = time.time() - t0
    results.append(dict(name=name, status=status, got=got, expected=exp,
                        tol=tol, seconds=round(dt, 2), note=note))
    mark = {"PASS": "✓", "FAIL": "✗", "ERROR": "!"}[status]
    g = _fmt(got)
    e = _fmt(exp)
    print(f"  {mark} {name:<34} {g:>14}  ожидалось {e:>14}"
          f"  ({dt:4.1f} с){('  ' + note) if note else ''}", flush=True)
    return status


def _fmt(v):
    if v is None:
        return "—"
    if isinstance(v, str):
        return v
    if isinstance(v, (list, tuple)):
        return "(" + ", ".join(_fmt(x) for x in v) + ")"
    try:
        if v == 0:
            return "0"
        if abs(v) >= 1e-3:
            return f"{v:.6g}"
        return f"{v:.2e}"
    except Exception:
        return str(v)


def close(got, exp, tol):
    return got is not None and abs(got - exp) <= tol


class frozen:
    """Сохранить и восстановить глобалы солвера вокруг проверки."""

    def __enter__(self):
        self.ophi = S.OPHI0
        self.ob = S.OB0
        return self

    def __exit__(self, *a):
        S.OPHI0, S.OB0 = self.ophi, self.ob
        return False


# ---------------------------------------------------------------- быстрые

def t_data():
    z, val, qty, cov = P.load_desi()
    n = len(z)
    det = float(np.linalg.det(cov))
    sym = float(np.max(np.abs(cov - cov.T)))
    diag = np.diag(cov)
    ly_a, ly_b = qty[-2], qty[-1]
    ok = (n == 13 and cov.shape == (13, 13) and det > 0 and sym < 1e-12
          and np.all(diag > 0) and z[-1] == 2.33
          and {ly_a, ly_b} == {"DH_over_rs", "DM_over_rs"} and ly_a == "DH_over_rs")
    return dict(n=n, det=det, sym=sym), dict(n=13, LyA="DH then DM"), ok


def t_lcdm_bao():
    """chi2_lcdm сам профилирует Ωm и A; сверяем тройку и то, что это минимум."""
    import background_planck as BP
    z, val, qty, cov = P.load_desi()
    c2, om, A = P.chi2_lcdm(OM_LCDM_BAO, z, val, qty, cov)   # аргумент om не используется
    c2b, omb, Ab = P.chi2_lcdm(0.0, z, val, qty, cov)        # детерминизм
    lo = BP.lcdm_eval(0.28, z, val, qty, cov)["chi2"]
    hi = BP.lcdm_eval(0.32, z, val, qty, cov)["chi2"]
    ok = (close(c2, CHI2_LCDM_BAO, 1e-3) and close(om, OM_LCDM_BAO, 1e-3)
          and close(A, A_LCDM_BAO, 1e-3) and c2 == c2b and om == omb
          and lo > c2 and hi > c2)
    return (round(c2, 5), round(om, 4), round(A, 4)), \
        (CHI2_LCDM_BAO, OM_LCDM_BAO, A_LCDM_BAO), ok


def t_lcdm_growth():
    E = G.e_of_a_lcdm(0.30)
    c2, s8, n = G.chi2_fsigma8(E, 0.30)
    ok = close(c2, 13.719, 0.01) and close(s8, 0.7501, 5e-4)
    return (c2, round(s8, 4)), (13.719, 0.7501), ok


def t_units():
    """A = c/(H0 rd): h = c/(A rd)/100; при A = 29,5246 обязано быть h ≈ 0,690."""
    h = C_KMS / (A_LCDM_BAO * RD) / 100.0
    ok = close(h, 0.6901, 5e-4)
    return h, 0.6901, ok


# ------------------------------------------------------------------ солвер

def t_solver_dc0():
    with frozen():
        S.OPHI0, S.OB0 = 0.70, 0.05
        r = S.node(0.9, 0.0, "B")
    ok = (close(r["R0"], R0_TARGET, 2e-6)
          and r["closure_drift"] < CLOSURE_MAX
          and close(r["om_c0"], 0.2499, 1e-3))
    return (round(r["R0"], 6), f"cl={r['closure_drift']:.1e}"), (R0_TARGET, "cl<1e-10"), ok


def t_solver_dc01_b():
    with frozen():
        S.OPHI0, S.OB0 = 0.70, 0.05
        r = S.node(1.5, 0.1, "B")
    ok = close(r["R0"], R0_TARGET, 2e-6) and close(r["weff0"], -0.4397, 1e-3)
    return (round(r["R0"], 6), round(r["weff0"], 4)), (R0_TARGET, -0.4397), ok


def t_solver_dc01_a():
    with frozen():
        S.OPHI0, S.OB0 = 0.70, 0.05
        r = S.node(1.5, 0.1, "A")
    ok = close(r["R0"], R0_TARGET, 2e-6) and close(r["weff0"], -0.5086, 1e-3)
    return (round(r["R0"], 6), round(r["weff0"], 4)), (R0_TARGET, -0.5086), ok


def t_split():
    """χ² при фиксированном Ωm не зависит от разбиения Ωb/Ωc (§2.12)."""
    z, val, qty, cov = P.load_desi()
    om = 0.3165
    out = []
    for ob in (0.05, 0.02237 / (0.6706 ** 2)):
        with frozen():
            S.OPHI0, S.OB0 = 1.0 - om - S.OR0, ob
            r = S.node(0.9, 0.0, "B")
            c2, A = P.chi2_family(r, z, val, qty, cov)
        out.append(c2)
    ok = abs(out[0] - out[1]) < 1e-6 and close(out[0], 10.58184, 5e-3)
    return round(out[0], 5), 10.58184, ok


# --------------------------------------------------------------- медленные

def t_planck_control():
    """ΛCDM в фиксированной точке фона: 0.2999 / 0.6890 / 10.3484.
    Аналитический ΛCDM, солвер не нужен — проверка быстрая."""
    import background_planck as BP
    z, val, qty, cov = P.load_desi()
    om = BP.solve("harness-ΛCDM", lambda o: BP.lcdm_eval(o, z, val, qty, cov))
    if om is None:
        return None, "сходимость", False
    d = BP.lcdm_eval(om, z, val, qty, cov)
    ok = (close(om, 0.2999, 2e-3) and close(d["h"], 0.6890, 2e-3)
          and close(d["chi2"], 10.3484, 2e-3))
    return (round(om, 4), round(d["h"], 4), round(d["chi2"], 4)), (0.2999, 0.6890, 10.3484), ok


def t_joint_control():
    """δc = 0 в joint_cmb обязано дать §2.12: 0.3165 / 0.6706 / 10.5957."""
    import joint_cmb as J
    z, val, qty, cov = P.load_desi()
    with frozen():
        r = J.solve(0.9, 0.0, "B", z, val, qty, cov, transfer=False, verbose=False)
    ok = (close(r["om_m"], 0.3165, 2e-3) and close(r["h"], 0.6706, 2e-3)
          and close(r["chi2"], 10.5957, 5e-3))
    return (round(r["om_m"], 4), round(r["h"], 4), round(r["chi2"], 4)), \
        (0.3165, 0.6706, 10.5957), ok


def t_synthetic():
    """Синтетика: данные, сгенерированные ΛCDM при Ωm = 0,30, обязаны
    вернуть χ² ≈ 0 и Ωm = 0,30. Ловит систематику в расстояниях/фите A."""
    z, val, qty, cov = P.load_desi()
    om0 = 0.30
    OR = 2.469e-5
    E = lambda zz: math.sqrt(om0 * (1 + zz) ** 3 + OR + (1 - om0 - OR))
    dm, dh = P.distances(E)
    A = 29.9
    fake = []
    for zi, q in zip(z, qty):
        if q == "DM_over_rs":
            fake.append(A * dm(zi))
        elif q == "DH_over_rs":
            fake.append(A * dh(zi))
        else:
            fake.append((zi * (A * dm(zi)) ** 2 * (A * dh(zi))) ** (1 / 3))
    fake = np.array(fake)
    c2, om, Ahat = P.chi2_lcdm(0.3, z, fake, qty, cov)
    ok = c2 < 1e-6 and close(om, om0, 2e-3) and close(Ahat, A, 1e-2)
    return (round(c2, 8), round(om, 4), round(Ahat, 3)), (0.0, om0, A), ok


FAST = [("данные DESI: 13 комп., det, Lyα", t_data, None),
        ("ΛCDM BAO-контроль", t_lcdm_bao, 1e-3),
        ("единицы A→h", t_units, 5e-4),
        ("ΛCDM рост fσ8", t_lcdm_growth, None),
        ("планковский контроль ΛCDM", t_planck_control, 2e-3),
        ("синтетика ΛCDM", t_synthetic, 1e-6)]

FULL = [("R(0), δc=0, m=0.9 B", t_solver_dc0, 2e-6),
        ("R(0), δc=0.1, m=1.5 B", t_solver_dc01_b, 2e-6),
        ("R(0), δc=0.1, m=1.5 A", t_solver_dc01_a, 2e-6),
        ("χ² независим от Ωb/Ωc", t_split, 1e-6)]

SLOW = [("контроль joint_cmb (δc=0)", t_joint_control, 2e-3)]


def main():
    level = 0
    for a in sys.argv[1:]:
        if a == "--full":
            level = max(level, 1)
        elif a == "--slow":
            level = 2
    todo = list(FAST)
    if level >= 1:
        todo += FULL
    if level >= 2:
        todo += SLOW

    print("=" * 78)
    print(f"ВАЛИДАЦИОННЫЙ ХАРНЕСС — модуль 9   ({len(todo)} проверок)")
    print("=" * 78)
    for name, fn, tol in todo:
        check(name, fn, tol)

    bad = [r for r in results if r["status"] != "PASS"]
    print()
    print("-" * 78)
    print(f"итог: {len(results) - len(bad)}/{len(results)} прошло"
          + ("" if not bad else f", провал: {', '.join(r['name'] for r in bad)}"))
    data = dict(when=time.strftime("%Y-%m-%dT%H:%M:%S"), ok=not bad,
                summary=f"{len(results) - len(bad)}/{len(results)}", checks=results)
    try:
        json.dump(data, open(OUT, "w"), indent=1, ensure_ascii=False, default=float)
        print(f"записано: {OUT}")
    except Exception as e:
        print(f"⛔ json не записан: {e}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
