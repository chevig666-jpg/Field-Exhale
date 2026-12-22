"""Portable read-only regression of criterion4-l2708-20261218 from release files."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile

import numpy as np

LINUX = Path(__file__).resolve().parents[1] / "Linux"
DATA = LINUX / "Данные-КМВ"
REPORTS = LINUX / "Отчёты-расчётов"
DIAG = LINUX / "Расчётные-машины/Оптимизация/диагностика_20261212"
DC = DATA / "cmb11b_cl_dc000_l2708_20261218.npz"
CHECK = REPORTS / "dc0_check_product_20261218.json"


def verify(path, expected):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"{path}: hash mismatch")


def main():
    manifest = REPORTS / "SHA256SUMS_criterion4_l2708_20261218.txt"
    verify(manifest, "02c11a64be4961c9d9ddb181e90f1e8dda313f2840b330264291821328da103b")
    for line in manifest.read_text().splitlines():
        sha, file = line.split("  ")
        verify(LINUX.parent / file, sha)
    frozen = json.loads((REPORTS / "lensed_chi2_verdict_20261218.json").read_text())
    verify(LINUX.parent / frozen["script"], frozen["script_sha256"])
    # The historical verdict reads P1 metrics from JSON. Recompute them first.
    with np.load(DC) as z, np.load(DATA / "camb_linear_ref_dc000_l2508_20261217.npz") as ref:
        pp = z["Cl_PP_dimless"][:2499]
        control = ref["Cl_camb_PP_linear_dc000"][2:2501]
    p1 = json.loads(CHECK.read_text())["p1_full"]
    starts = np.array([2, *range(50, 2000, 50), 2001, *range(2050, 2500, 50)]) - 2
    bands = np.add.reduceat(pp, starts) / np.add.reduceat(control, starts)
    np.testing.assert_allclose(bands, [r["ratio"] for r in p1["bands"]], rtol=1e-11)
    errors = 100 * np.abs(pp / control - 1)
    np.testing.assert_allclose([errors[:1999].max(), errors[1999:].max(), pp[-1]/control[-1]],
                               [p1[k] for k in ("point_max_low_pct", "point_max_high_pct",
                                               "ratio_L2500")], rtol=1e-9)
    sys.path.insert(0, str(DIAG))
    import lensed_chi2_verdict_20261217 as verdict
    verdict.PL.BASE = str(LINUX / "Первоисточники/planck/likelihood/plik_lite/"
                          "plik_lite_v22_TTTEEE.clik/clik/lkl_0/_external") + "/"
    with tempfile.TemporaryDirectory() as folder:
        result = Path(folder) / "result.json"
        sys.argv = [str(verdict.__file__), "--p1-dc0-check", str(CHECK),
                    "--p1-dc0-product", str(DC), "--json-out", str(result)]
        if verdict.main():
            raise SystemExit("replay failed")
        actual = json.loads(result.read_text())
    for key in ("chi2_A_full", "chi2_GR_NL_recomputed", "delta_chi2_full"):
        np.testing.assert_allclose(actual["chi2"][key], frozen["chi2"][key],
                                   rtol=0, atol=1e-6)
    if actual["verdicts"] != frozen["verdicts"]:
        raise ValueError("verdict changed")
    print("Release hashes, P1, chi-square and verdicts reproduced.")


if __name__ == "__main__":
    main()
