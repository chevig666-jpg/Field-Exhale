"""Small offline regression cases. Run with python -m unittest discover -s tests."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOLVERS = ROOT / "Linux/Расчётные-машины"
sys.path[:0] = [str(SOLVERS / name) for name in ("Оптимизация", "Независимый-эталон-C")]
import cmb11b_cl as driver
import c_validate as gate
from c_project_pp import integrate_cl_pp


class Integrity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.ks = np.array([0.01, 0.02])
        self.options = dict(solver="LSODA", n_uniform=10000, bg_sha256="b",
                            grid_sha256="g", config=dict(excluded=np.array([], int),
                            driver_sha256="version", jac_sparse=True, physical_bg=True))
        self.p = self.d / "left.npz"
        self.q = self.d / "right.npz"
        self.out = self.d / "merged.npz"
        a = np.ones((2, 2))
        with patch.object(driver, "_HAS_PHONE", False):
            for file, mask in [(self.p, [1, 0]), (self.q, [0, 1])]:
                driver.save_checkpoint(file, self.ks, a, a, 3*a, np.array(mask, bool),
                                       3, "unit", **self.options)

    def merge(self):
        return subprocess.run([sys.executable, ROOT / "tools/merge_checkpoint_shards.py",
                               "--output", self.out, self.p, self.q],
                              capture_output=True, text=True)

    def read(self, file):
        return driver.load_checkpoint(file, self.ks, 3, "unit",
                                      a_start=driver.M.A_START, **self.options)

    def test_roundtrip(self):
        result = self.merge()
        self.assertEqual(result.returncode, 0, result.stderr)
        _, _, phi, done, *_ = self.read(self.out)
        self.assertTrue(done.all() and (phi == 3).all())

    def test_bad_shards(self):
        raw = self.q.read_bytes()
        for key, value in [("PH", None), ("TH", np.full((2, 2), np.nan)),
                           ("EH", np.zeros((2, 1))), ("cmb_sha256", "stale"),
                           ("done", [0, 0]), ("done", [0, 2])]:
            with self.subTest(key=key):
                self.q.write_bytes(raw)
                with np.load(self.q) as z:
                    changed = dict(z)
                if value is None:
                    del changed[key]
                else:
                    changed[key] = value
                np.savez(self.q, **changed)
                self.assertNotEqual(self.merge().returncode, 0)
                self.assertFalse(self.out.exists())
                if key != "done" or value != [0, 0]:
                    with self.assertRaises((ValueError, KeyError)):
                        self.read(self.q)

    def test_background_bounds(self):
        for dc in gate.FROZEN:
            b = gate.load_bg(dc)
            b.check_start(1e-6)
            with self.assertRaises(ValueError):
                b.check_start(1e-7)
            self.assertEqual(b.chi_rec, b.eta0 - b.d["eta"][b.d["g"].argmax()])

    def test_projection_inputs(self):
        phi = np.ones((2, 1))
        self.assertGreater(integrate_cl_pp(self.ks, phi, 2)[0], 0)
        for k, kw in [(self.ks[::-1], {}), (self.ks, dict(excluded=[-1])),
                      (self.ks, dict(tail_ks=[1.])), (self.ks, dict(tail_PH=phi))]:
            with self.assertRaises(ValueError):
                integrate_cl_pp(k, phi, 2, **kw)
