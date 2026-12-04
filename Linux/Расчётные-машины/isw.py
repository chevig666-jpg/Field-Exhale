"""Модуль 7: ISW — базовая линия (протокол KANON.md §4.7, ревизия 03.12.2026).

Физика (линейная теория, субгоризонтные моды):
    Φ(k,a) = (3/2) Ωm0 (H0/k)^2 δ(k,a) / a,   δ(k,a) = D(a) δ0
  => Φ ∝ g(a) = D(a)/a.
    ISW: ΔT/T = -2 ∫ (∂Φ/∂t) dt = -2 [Φ(0) - Φ(rec)]
  => амплитуда в единицах Φ_rec:  A = 2 [1 - g(0)/g(rec)].
    Отношение к ΛCDM:              A/A_ΛCDM = (1-r)/(1-r_ΛCDM),
    где r = g(0)/g(rec) = Φ0/Φrec.

Фоны:
  EdS          — D = a, значит g = const, r = 1, A = 0 (физический контроль).
  matter+Λ     — machine.build(Omr_=0), без излучения (старый якорь 0,78).
  ΛCDM         — machine.build() при Ωm = 0,30, с излучением, честная мода r = 0,637484.

Семейный ISW (δc ≠ 0) здесь НЕ считается: нужны δφ, δc, Φ, Ψ — это машина 11.
Модуль 7 даёт только базовую линию и её отношение к ΛCDM.
"""
from __future__ import annotations

import json
import math
import os
import sys

import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import machine as M

RUN = "/tmp/opencode/run"


def build_lcdm():
    """ΛCDM с излучением: честная растущая мода, r = Φ0/Φrec."""
    return M.build()


def build_matter_lambda():
    """matter+Λ без излучения: старый якорь 0,78."""
    return M.build(Omr_=0.0, u0=1.0)


def r_eds():
    """EdS: D = a, g = D/a = const, r = 1, ISW = 0."""
    return 1.0


def g_of(b):
    """g(a) = D(a)/a, нормированная на g(rec) = 1."""
    a = b["a"]
    g = b["D"] / a
    i = b["i_rec"]
    return b["N"], g / g[i], i


def isw_amplitude(r):
    """A = 2(1-r) в единицах Φ_rec."""
    return 2.0 * (1.0 - r)


def isw_over_lcdm(r, r_lcdm):
    """A/A_ΛCDM = (1-r)/(1-r_ΛCDM)."""
    return (1.0 - r) / (1.0 - r_lcdm)


def decay_integral(b):
    """∫_{rec}^{0} |dg/dN| dN — полная вариация потенциала (контроль)."""
    N, g, i = g_of(b)
    Ns, gs = N[i:], g[i:]
    dg = np.gradient(gs, Ns)
    return float(np.trapezoid(np.abs(dg), Ns))


def main():
    print("=" * 78)
    print("МОДУЛЬ 7: ISW — БАЗОВАЯ ЛИНИЯ (протокол KANON.md §4.7)")
    print("=" * 78)

    b_l = build_lcdm()
    b_m = build_matter_lambda()
    r_l = float(b_l["r"])
    r_m = float(b_m["r"])
    r_e = r_eds()

    rows = []
    for name, r in (("EdS", r_e), ("matter+Λ", r_m), ("ΛCDM", r_l)):
        A = isw_amplitude(r)
        ratio = isw_over_lcdm(r, r_l)
        rows.append({"background": name, "r": r, "A": A, "A_over_LCDM": ratio})
        print(f"  {name:<10}  Φ0/Φrec = {r:.6f}   A = {A:.6f}   A/A_ΛCDM = {ratio:.6f}")

    print("\n  Контроли:")
    print(f"  EdS: r = {r_e:.6f}, A = {isw_amplitude(r_e):.6f}  (ожидалось 1 и 0)")
    print(f"  ΛCDM: r = {r_l:.6f}  (ожидалось 0,637484)")
    print(f"  matter+Λ: r = {r_m:.6f}  (ожидалось 0,77901)")

    # Контроль интеграла: для монотонного g полная вариация = 1 - r.
    print("\n  Контроль интеграла ∫|dg/dN|dN против 1-r:")
    for name, b, r in (("matter+Λ", b_m, r_m), ("ΛCDM", b_l, r_l)):
        I = decay_integral(b)
        print(f"  {name:<10}  ∫ = {I:.6f}   1-r = {1-r:.6f}   разн. = {I-(1-r):+.2e}")

    # Артефакт старого якоря 0,78: во сколько раз он занижает ISW ΛCDM.
    artifact = isw_amplitude(r_l) / isw_amplitude(r_m)
    print(f"\n  Старый якорь 0,78: A(ΛCDM)/A(0,78) = {artifact:.6f}")
    print(f"  => старые 2,1–4,5 при честной базе масштабируются в 1/{artifact:.3f} = "
          f"{1/artifact:.3f}")

    os.makedirs(RUN, exist_ok=True)
    out = {
        "rows": rows,
        "artifact_078": artifact,
        "note": "family ISW requires module 11; this is baseline only",
    }
    with open(os.path.join(RUN, "isw.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\n  записано: {os.path.join(RUN, 'isw.json')}")
    return out


if __name__ == "__main__":
    main()
