"""Small cross-checks of the dated C0 and early-time records, without a new solve."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "Linux/Отчёты-расчётов"


def record(name):
    return json.loads((REPORTS / f"{name}_20261222.json").read_text(encoding="utf-8"))


class ReleasedRecords(unittest.TestCase):
    def test_scientific_gate_is_separate_from_job_status(self):
        c0 = record("C0_start")
        self.assertEqual(c0["actions_conclusion"], "success")
        self.assertEqual((c0["verified_shards"], c0["unique_rows"]), (16, 162))
        self.assertEqual(c0["unique_rows"], c0["expected_rows"])
        self.assertEqual((c0["status"], c0["decision"]), ("FAIL", "STOP"))
        self.assertEqual(c0["failed"], sum(p["n_failed"] for p in c0["pairs"].values()))
        self.assertEqual((c0["failed"], c0["comparisons"]), (196, 300))
        for pair in c0["pairs"].values():
            x, y = pair["sum_i"], pair["sum_j"]
            self.assertAlmostEqual(100 * abs(x-y) / min(x, y), pair["max_pct"], places=8)
            self.assertEqual(pair["max_pct"] > 100*c0["band_limit"], pair["n_failed"] > 0)

    def test_transport_bound_and_order_forecast(self):
        ic = record("IC1_summary")
        self.assertEqual((ic["IC1b"]["states"], ic["B1"]["cases"], ic["B2b"]["cases"]),
                         (162, 180, 54))
        forecast = record("B1_forecast")
        self.assertEqual(ic["B1"]["bounds"], forecast["backgrounds"])
        for background in forecast["backgrounds"].values():
            for case in background:
                start, end = case["first"], case["last"]
                gain = (start["a"] / end["a"]) * (start["H_conf"] / end["H_conf"])**2
                self.assertAlmostEqual(case["gain"] / gain, 1)
                self.assertAlmostEqual(case["raw_sufficient"] * gain / 5e-7, 1)
        self.assertEqual(ic["B3"]["constant_order"], "unsupported")
        for score in ic["B3"]["results"].values():
            self.assertAlmostEqual(score["E_816"] / score["predicted"], score["ratio"])

    def test_lsoda_exceedances_and_input_identity(self):
        ls = record("IC_L_summary")
        self.assertEqual(ls["source"], record("C0_start")["solver_sha256"])
        protocol = REPORTS / "prereg_IC_L_20261222.md"
        self.assertEqual(hashlib.sha256(protocol.read_bytes()).hexdigest(), ls["protocol"])
        self.assertIn(ls["code"], protocol.read_text(encoding="utf-8"))
        self.assertEqual((ls["status"], ls["completed"], ls["decision"]),
                         ("complete", 486, "FAIL / STOP"))
        failures = ls["endpoint_failures"]
        self.assertEqual({row["seed"] for row in failures}, {"a7"})
        self.assertEqual(len({(q["level"], q["id"], q["seed"]) for q in failures}), 35)
        self.assertEqual(Counter(q["level"] for q in failures), dict(std=22, tight=9, extra=4))
        for level, stats in ls["summary"].items():
            values = [q["ham"] for q in failures if q["level"] == level]
            by_start = ls["counts_by_start"][level].values()
            self.assertEqual(sum(m["count"] for m in by_start), 162)
            self.assertTrue(all(v > ls["limits"]["constraint"] for v in values))
            self.assertEqual(len(values), stats["totals"]["over_h"])
            self.assertEqual(max(values), stats["metrics"]["constraint"]["maximum"])
            for key in ("over_R", "over_V", "over_h"):
                self.assertEqual(sum(m[key] for m in by_start), stats["totals"][key])
        self.assertEqual(ls["post_hoc"]["still_over"], len(failures))
        self.assertEqual(ls["post_hoc"]["endpoint_equal"], len(failures))
