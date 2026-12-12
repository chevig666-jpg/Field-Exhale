"""χ² семейной модели против plik_lite v22 TTTEEE (модель против данных).

Модель V3 имеет l = 2…1500. Поэтому из 613 бинов plik_lite берутся
только те, чьё окно целиком лежит в l ≤ 1500; это первый проход по
доступному диапазону модели, а не полный 613-биновый вектор. Полный
вектор требует продолжить модель до l = 2508 (TT) и 1996 (TE/EE).
Никакого порога по невязке здесь нет: χ² — число, критерий 4 им не
закрывается.
"""
import json
import numpy as np

BASE = ("/root/Field-Exhale/Linux/Первоисточники/planck/likelihood/"
        "plik_lite/plik_lite_v22_TTTEEE.clik/clik/lkl_0/_external/")
V3 = ("/root/Field-Exhale/Linux/Данные-КМВ/"
      "cmb11b_cl_project71_v3_20261212.npz")
OUT = ("/root/Field-Exhale/Linux/Данные-КМВ/"
       "planck_lite_model_chi2_20261212.json")
N_TT, N_TE, N_EE = 215, 199, 199
STARTS = {"TT": 0, "TE": 2479, "EE": 4958}
IDX0 = {"TT": 0, "TE": 215, "EE": 430}
L0 = 30
LMAX_MODEL = 1500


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
        dl = np.full(2509, np.nan)
        ok = (l >= 0) & (l <= 2508)
        dl[l[ok]] = th[ok, col]
        cl = np.full(2509, np.nan)
        ll = np.arange(2509)
        cl[1:] = dl[1:] * 2.0 * np.pi / (ll[1:] * (ll[1:] + 1.0))
        out[tag] = cl
    return out


def model_arrays():
    """Вернуть C_l, индексированные по l (0..lmax), а не по позиции.

    В npz `Cl_uK2[i]` соответствует l = ls[i] = i + 2. Раньше bin_model
    брал cl[l] как индекс, что сдвигало модель на 2 по l; это давало
    ложное χ². Здесь массив разложен по l, как у теории.
    """
    d = np.load(V3)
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
    rows = []
    for tag, j in sel:
        offset = {"TT": 0, "TE": N_TT, "EE": N_TT + N_TE}[tag]
        rows.append(offset + j)
    rows = np.array(rows)

    def chi2(xv, mv, cv):
        d = xv - mv
        return float(d @ np.linalg.solve(cv, d))

    # проверка подвыборки на официальной модели: χ² должен быть ≈ dof
    th = load_theory(BASE +
                     "bf_lite_plikTTTEEE_v22b_lowl_simall.minimum.theory_cl")
    bf = np.array([bin_model(th[tag], tag, j, blmin, blmax, w)
                   for tag, j in sel])
    chi_bf = chi2(x[rows], bf, cov[np.ix_(rows, rows)])

    cl, ls = model_arrays()
    if ls.min() < 2 or ls.max() < LMAX_MODEL:
        raise RuntimeError("model l grid does not cover 2..1500")
    # контроль индексации: cl[30] обязан быть значением V3 при l=30
    _d = np.load(V3)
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
        dd = d[r]
        per[tag] = dict(
            bins=len(r),
            chi2=float(dd @ np.linalg.solve(cv[np.ix_(r, r)], dd)),
            rms_pull=float(np.sqrt(np.mean(pull[r] ** 2))),
            max_pull=float(np.abs(pull[r]).max()),
            lmax=int(max(window_l(tag, j, blmin, blmax)[0].max()
                         for t, j in sel if t == tag)),
        )

    # отношения модель/данные по бинам (для диагностики, не вердикт)
    ratio = m / x[rows]
    ip = int(np.argmax(np.abs(pull)))
    tag_p, j_p = sel[ip]
    l_p, idx_p = window_l(tag_p, j_p, blmin, blmax)
    l_pull = float(np.sum(l_p * w[idx_p]) / np.sum(w[idx_p]))
    out = dict(
        status="model against data; partial l<=1500 vector",
        model="cmb11b_cl_project71_v3_20261212.npz",
        likelihood="plik_lite_v22_TTTEEE",
        bins_total=613,
        bins_used=dof,
        bins_skipped=613 - dof,
        lmax_model=LMAX_MODEL,
        chi2=chi,
        dof=dof,
        chi2_per_dof=chi / dof,
        max_abs_pull=float(np.abs(pull).max()),
        max_abs_pull_bin=[tag_p, j_p],
        max_abs_pull_l=l_pull,
        rms_pull=float(np.sqrt(np.mean(pull ** 2))),
        ratio_median=float(np.median(ratio)),
        tool_check_best_fit_chi2=chi_bf,
        tool_check_best_fit_dof=dof,
        tool_check_best_fit_chi2_per_dof=chi_bf / dof,
        per_block=per,
        note=("Модель V3 имеет l=2..1500; взяты только бины с окном "
              "l<=1500. Это не полный 613-биновый вектор plik_lite; "
              "χ² не закрывает критерий 4."),
    )
    print(json.dumps(out, indent=1, ensure_ascii=False))
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("saved", OUT)


if __name__ == "__main__":
    main()
