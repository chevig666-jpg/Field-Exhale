"""χ² семейной модели против plik_lite v22 TTTEEE, все 613 бинов.

Модель — `cmb11b_cl_family_l2508_20261212.npz` (TT до l=2508, TE/EE
до 1996; массив до l=2508). В отличие от первого прохода
(`planck_lite_model_chi2_20261212.py`, 507 бинов при l<=1500), здесь
используются все бины plik_lite. Это по-прежнему сравнение модели с
данными, а не с контролем: критерий 4 χ² не закрывает и не заменяет.
"""
import json
import numpy as np

BASE = ("/root/Field-Exhale/Linux/Первоисточники/planck/likelihood/"
        "plik_lite/plik_lite_v22_TTTEEE.clik/clik/lkl_0/_external/")
MODEL = ("/root/Field-Exhale/Linux/Данные-КМВ/"
         "cmb11b_cl_family_l2508_20261212.npz")
OUT = ("/root/Field-Exhale/Linux/Данные-КМВ/"
       "planck_lite_model_chi2_full_20261212.json")
N_TT, N_TE, N_EE = 215, 199, 199
STARTS = {"TT": 0, "TE": 2479, "EE": 4958}
IDX0 = {"TT": 0, "TE": 215, "EE": 430}
L0 = 30
LMAX_MODEL = 2508


def load_planck():
    dat = np.loadtxt(BASE + "cl_cmb_plik_v22.dat")
    x, sig = dat[:, 1], dat[:, 2]
    raw = open(BASE + "c_matrix_plik_v22.dat", "rb").read()
    a = np.frombuffer(raw, dtype="<f8", count=613 * 613, offset=4)
    m = a.reshape(613, 613, order="F")
    cov = np.triu(m) + np.triu(m, 1).T
    blmin = np.loadtxt(BASE + "blmin.dat").astype(int)
    blmax = np.loadtxt(BASE + "blmax.dat").astype(int)
    w = np.loadtxt(BASE + "bweight.dat")
    return x, sig, cov, blmin, blmax, w


def load_theory(path):
    th = np.loadtxt(path)
    l = th[:, 0].astype(int)
    out = {}
    for tag, col in (("TT", 1), ("TE", 2), ("EE", 3)):
        dl = np.full(LMAX_MODEL + 1, np.nan)
        ok = (l >= 0) & (l <= LMAX_MODEL)
        dl[l[ok]] = th[ok, col]
        cl = np.full(LMAX_MODEL + 1, np.nan)
        ll = np.arange(LMAX_MODEL + 1)
        cl[1:] = dl[1:] * 2.0 * np.pi / (ll[1:] * (ll[1:] + 1.0))
        out[tag] = cl
    return out


def model_arrays():
    """C_l, индексированные по l; в npz Cl_uK2[i] соответствует i+2."""
    d = np.load(MODEL)
    ls = d["ls"].astype(int)
    lmax = int(ls.max())
    out = {}
    for tag, key in (("TT", "Cl_uK2"), ("TE", "Cl_TE_uK2"),
                     ("EE", "Cl_EE_uK2")):
        arr = np.full(lmax + 1, np.nan)
        arr[ls] = d[key]
        out[tag] = arr
    return out, ls


def window_l(tag, j, blmin, blmax):
    i = IDX0[tag] + j
    idx = np.arange(blmin[i], blmax[i] + 1)
    return L0 + (idx - STARTS[tag]), idx


def selected_bins(blmin, blmax):
    sel = []
    for tag, n in (("TT", N_TT), ("TE", N_TE), ("EE", N_EE)):
        for j in range(n):
            l, _ = window_l(tag, j, blmin, blmax)
            if l.max() <= LMAX_MODEL:
                sel.append((tag, j))
            else:
                raise RuntimeError(
                    f"{tag} bin {j} window reaches l={l.max()} > "
                    f"{LMAX_MODEL}")
    return sel


def bin_model(cl, tag, j, blmin, blmax, w):
    l, idx = window_l(tag, j, blmin, blmax)
    vals = cl[l]
    if np.any(~np.isfinite(vals)):
        raise RuntimeError(f"non-finite model at {tag} bin {j}")
    return float(np.sum(vals * w[idx]))


def main():
    x, sig, cov, blmin, blmax, w = load_planck()
    sel = selected_bins(blmin, blmax)
    if len(sel) != 613:
        raise RuntimeError(f"expected 613 bins, got {len(sel)}")
    rows = np.arange(613)

    def chi2(xv, mv, cv):
        d = xv - mv
        return float(d @ np.linalg.solve(cv, d))

    th = load_theory(BASE +
                     "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    bf = np.array([bin_model(th[tag], tag, j, blmin, blmax, w)
                   for tag, j in sel])
    chi_bf = chi2(x[rows], bf, cov[np.ix_(rows, rows)])

    cl, ls = model_arrays()
    if ls.min() < 2 or ls.max() < LMAX_MODEL:
        raise RuntimeError("model l grid does not cover 2..2508")
    _d = np.load(MODEL)
    _i30 = int(np.where(ls == 30)[0][0])
    if not np.isclose(cl["TT"][30], _d["Cl_uK2"][_i30], rtol=1e-12):
        raise RuntimeError("model l indexing broken")
    m = np.array([bin_model(cl[tag], tag, j, blmin, blmax, w)
                  for tag, j in sel])
    d = x[rows] - m
    cv = cov[np.ix_(rows, rows)]
    chi = chi2(x[rows], m, cv)
    dof = len(rows)
    pull = d / sig[rows]

    per = {}
    for tag in ("TT", "TE", "EE"):
        r = np.array([i for i, (t, _) in enumerate(sel) if t == tag])
        per[tag] = dict(
            bins=len(r),
            chi2=float(d[r] @ np.linalg.solve(cv[np.ix_(r, r)], d[r])),
            rms_pull=float(np.sqrt(np.mean(pull[r] ** 2))),
            max_pull=float(np.abs(pull[r]).max()),
            lmax=int(max(window_l(tag, j, blmin, blmax)[0].max()
                         for t, j in sel if t == tag)),
        )

    bands = {}
    for lo, hi in ((30, 500), (501, 800), (801, 1500), (1501, 2508),
                   (30, 1500), (30, 2508)):
        r = np.array([i for i, (t, j) in enumerate(sel)
                      if lo <= float(np.mean(window_l(t, j, blmin, blmax)[0]))
                      <= hi])
        if len(r):
            bands[f"{lo}-{hi}"] = dict(
                bins=int(len(r)),
                chi2=float(d[r] @ np.linalg.solve(cv[np.ix_(r, r)], d[r])),
                per_bin=float((d[r] @ np.linalg.solve(
                    cv[np.ix_(r, r)], d[r])) / len(r)),
            )

    ratio = m / x[rows]
    order = np.argsort(-np.abs(pull))
    top = []
    for i in order[:10]:
        tag, j = sel[int(i)]
        l, idx = window_l(tag, j, blmin, blmax)
        l_pull = float(np.sum(l * w[idx]) / np.sum(w[idx]))
        top.append(dict(tag=tag, bin=int(j), l=l_pull,
                        data=float(x[rows[int(i)]]),
                        model=float(m[rows[int(i)]]),
                        pull=float(pull[int(i)])))
    out = dict(
        status="model against data; full 613-bin plik_lite vector",
        model=MODEL.split("/")[-1],
        likelihood="plik_lite_v22_TTTEEE",
        bins_total=613,
        bins_used=dof,
        bins_skipped=0,
        lmax_model=LMAX_MODEL,
        chi2=chi,
        dof=dof,
        chi2_per_dof=chi / dof,
        max_abs_pull=float(np.abs(pull).max()),
        max_abs_pull_bin=[top[0]["tag"], top[0]["bin"]],
        max_abs_pull_l=top[0]["l"],
        rms_pull=float(np.sqrt(np.mean(pull ** 2))),
        ratio_median=float(np.median(ratio)),
        tool_check_best_fit_chi2=chi_bf,
        tool_check_best_fit_dof=613,
        tool_check_best_fit_chi2_per_dof=chi_bf / 613,
        per_block=per,
        bands=bands,
        top_pulls=top,
        note=("Полный 613-биновый вектор plik_lite. χ² — сравнение "
              "модели с данными; критерий 4 им не закрывается. "
              "Спектр линейный, без линзирования: высокий χ² нельзя "
              "читать как приговор семье без линзированного спектра."),
    )
    print(json.dumps(out, indent=1, ensure_ascii=False))
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("saved", OUT)


if __name__ == "__main__":
    main()
