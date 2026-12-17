"""Доказательство систематики гибрида A в A/B (17.12.2026).

Считает на замороженном семейном продукте и контролях:
  B        = наш линзированный семейный спектр (Cl_*_lens_uK2);
  B_grpp   = тот же наш оператор lensed_cls на семейных нелинзенных
             входах с C_phi_phi GR-контроля (Cl_GR_lin_PP_linear);
  A_lin    = GR_lin_lensed * fam_unl / GR_lin_unl (мультипликативный
             гибрид с линейным GR-линзированием);
  A        = GR_NL * fam_unl / GR_lin_unl (замороженный гибрид A).

Печатает полосовые метрики l=30..1000 (полосы 50, как в A/B):
  B vs B_grpp  — ошибка оператора + разница C_phiphi семьи и GR;
  B_grpp vs A_lin — ошибка самой мультипликативной конструкции гибрида A
                    при точных входах и точном линейном операторе;
  A vs B       — замороженная метрика A/B.
Ничего не перезаписывает; только читает входы.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
from camb.correlations import lensed_cls

HERE = Path(__file__).resolve()
ROOT = HERE.parents[5]
D = ROOT / "Linux" / "Данные-КМВ"

LMAX = 2708
LOUT = 2508


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def prod_arr(prod, key: str) -> np.ndarray:
    a = np.asarray(prod[key], float)
    out = np.full(LMAX + 1, np.nan)
    ls = np.asarray(prod["ls_lensed"] if "lens" in key else prod["ls"], int)
    out[ls] = a
    return out


def control_arr(d, key: str) -> np.ndarray:
    a = np.asarray(d[key], float)
    out = np.full(LMAX + 1, np.nan)
    ls = np.asarray(d["ls"], int) if "ls" in d.files else np.arange(len(a))
    out[ls[:len(a)]] = a
    return out


def lens(TT, EE, TE, pp):
    lsm = np.arange(LMAX + 1, dtype=float)
    fac = lsm * (lsm + 1.0) / (2.0 * np.pi)
    lmax_conv = int(min(8000, LOUT + 50 + np.ceil((0.45 * LOUT + 400.0) * 2.0)))
    cls_in = np.zeros((LMAX + 1, 4))
    cls_in[2:2 + len(TT), 0] = TT * fac[2:2 + len(TT)]
    cls_in[2:2 + len(EE), 1] = EE * fac[2:2 + len(EE)]
    cls_in[2:2 + len(TE), 3] = TE * fac[2:2 + len(TE)]
    c = np.zeros(LMAX + 1)
    c[2:2 + len(pp)] = (lsm[2:2 + len(pp)] * (lsm[2:2 + len(pp)] + 1.0)) ** 2 * pp / (2.0 * np.pi)
    out = lensed_cls(cls_in, c, lmax=lmax_conv, lmax_lensed=LOUT,
                     sampling_factor=2.8, theta_max=np.pi / 16.0,
                     use_lensing_template=True, low_l_ee_taper=True)
    return {tag: out[2:, j] / fac[2:LOUT + 1]
            for j, tag in ((0, "TT"), (1, "EE"), (3, "TE"))}


def ab_bands():
    return [(30, 50, False)] + [(lo, lo + 50, lo + 50 == 1000)
                                for lo in range(50, 1000, 50)]


def main() -> int:
    paths = {
        "product": D / "cmb11b_cl_family_l2708_20261216_r2.npz",
        "gr_lin": D / "camb_gr_lin_control_20261216.npz",
        "gr_lensed": D / "camb_gr_lin_lensed_control_20261216.npz",
        "gr_nl": D / "camb_gr_nl_control_20261216.npz",
    }
    for name, p in paths.items():
        print(f"input {name} {p.name} size={p.stat().st_size} sha256={sha256_file(p)}")
    prod = np.load(paths["product"], allow_pickle=True)
    glin = np.load(paths["gr_lin"], allow_pickle=True)
    glens = np.load(paths["gr_lensed"], allow_pickle=True)
    gnl = np.load(paths["gr_nl"], allow_pickle=True)

    fam_unl = {tag: prod_arr(prod, key)[2:LOUT + 1]
               for tag, key in (("TT", "Cl_uK2"), ("EE", "Cl_EE_uK2"),
                                ("TE", "Cl_TE_uK2"))}
    gr_pp = np.asarray(glens["Cl_GR_lin_PP_linear"], float)[2:LOUT + 1]
    b_grpp = lens(fam_unl["TT"], fam_unl["EE"], fam_unl["TE"], gr_pp)
    B = {tag: prod_arr(prod, key)[2:LOUT + 1]
         for tag, key in (("TT", "Cl_TT_lens_uK2"),
                          ("EE", "Cl_EE_lens_uK2"),
                          ("TE", "Cl_TE_lens_uK2"))}
    glin_unl = {tag: control_arr(glin, f"Cl_GR_lin_{tag}_uK2")[2:LOUT + 1]
                for tag in ("TT", "EE", "TE")}
    glin_lens = {tag: control_arr(glens, f"Cl_GR_lin_lens_{tag}_uK2")[2:LOUT + 1]
                 for tag in ("TT", "EE", "TE")}
    gnl_arr = {tag: control_arr(gnl, f"Cl_GR_NL_{tag}_uK2")[2:LOUT + 1]
               for tag in ("TT", "EE", "TE")}

    ls = np.arange(30, 1001)
    result = {"inputs": {}, "sens": {}}
    for name, p in paths.items():
        result["inputs"][name] = {"file": p.name, "size": int(p.stat().st_size),
                                  "sha256": sha256_file(p)}
    for tag in ("TT", "EE"):
        alin = glin_lens[tag] * fam_unl[tag] / glin_unl[tag]
        a = gnl_arr[tag] * fam_unl[tag] / glin_unl[tag]
        rows = []
        for lo, hi, inc in ab_bands():
            m = (ls >= lo) & (ls <= hi if inc else ls < hi)
            idx = ls[m] - 2
            sb = float(np.sum(B[tag][idx]))
            sbg = float(np.sum(b_grpp[tag][idx]))
            sal = float(np.sum(alin[idx]))
            sa = float(np.sum(a[idx]))
            rows.append({
                "lo": lo, "hi": hi, "inclusive_hi": bool(inc),
                "B_vs_Bgrpp_pct": 100.0 * abs(sb - sbg) / sbg,
                "Bgrpp_vs_Alin_pct": 100.0 * abs(sbg - sal) / sal,
                "A_vs_B_pct": 100.0 * abs(sa - sb) / sb,
            })
        maxes = {k: max(r[k] for r in rows)
                 for k in ("B_vs_Bgrpp_pct", "Bgrpp_vs_Alin_pct", "A_vs_B_pct")}
        result["sens"][tag] = {"bands": rows, "max_pct": maxes}

    # TE пропущен: A/B-шум TE уже проверен отдельно; здесь EE/TT систематика.
    print("AB_SYSTEMATICS_JSON " + json.dumps(result, ensure_ascii=False))
    for tag in ("TT", "EE"):
        mx = result["sens"][tag]["max_pct"]
        print(f"{tag} max B_vs_Bgrpp={mx['B_vs_Bgrpp_pct']:.6f}% "
              f"Bgrpp_vs_Alin={mx['Bgrpp_vs_Alin_pct']:.6f}% "
              f"A_vs_B={mx['A_vs_B_pct']:.6f}%")
        for r in result["sens"][tag]["bands"]:
            if r["Bgrpp_vs_Alin_pct"] > 0.5 or r["A_vs_B_pct"] > 0.5:
                print(f"  [{r['lo']},{r['hi']}{']' if r['inclusive_hi'] else ')'} "
                      f"B_vs_Bgrpp={r['B_vs_Bgrpp_pct']:.6f}% "
                      f"Bgrpp_vs_Alin={r['Bgrpp_vs_Alin_pct']:.6f}% "
                      f"A_vs_B={r['A_vs_B_pct']:.6f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
