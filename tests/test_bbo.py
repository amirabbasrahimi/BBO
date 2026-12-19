import unittest
import numpy as np

from algorithms import bbo
from benchmarks import get_benchmark


def sphere(x):
    return float(np.sum(np.asarray(x) ** 2))


class BBOTests(unittest.TestCase):
    def test_sphere_returns_valid_solution(self):
        position, score, curve = bbo(
            sphere, 5, -5.0, 5.0, 80, 20,
            rng=np.random.default_rng(1234),
        )
        self.assertEqual(position.shape, (5,))
        self.assertTrue(np.all(position >= -5.0))
        self.assertTrue(np.all(position <= 5.0))
        self.assertTrue(np.isfinite(score))
        self.assertEqual(curve.shape, (80,))
        self.assertTrue(np.all(np.diff(curve) <= 1e-12))

    def test_reproducibility(self):
        first = bbo(sphere, 3, -3, 3, 30, 12, rng=np.random.default_rng(77))
        second = bbo(sphere, 3, -3, 3, 30, 12, rng=np.random.default_rng(77))
        np.testing.assert_allclose(first[0], second[0])
        self.assertAlmostEqual(first[1], second[1])
        np.testing.assert_allclose(first[2], second[2])

    def test_all_23_benchmarks_are_callable(self):
        for index in range(1, 24):
            name = f"F{index}"
            objective, lb, ub, dimension = get_benchmark(name)
            np.random.seed(123)
            value = float(objective(np.zeros(dimension)))
            self.assertTrue(np.isfinite(value), msg=name)
            self.assertLess(lb, ub)
            self.assertGreaterEqual(dimension, 2)

    def test_experiment_metadata_declares_benchmark_provenance_and_license(self):
        import json
        from pathlib import Path

        metadata_path = Path(__file__).resolve().parents[1] / "results" / "experiment_metadata.json"
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        self.assertEqual(
            metadata["benchmark_license_status"],
            "covered_by_repository_root_MIT_license",
        )
        self.assertIn("ai_assistance", metadata["benchmark_provenance"])
        self.assertIn("not to third-party", metadata["benchmark_scope_note"])

    def test_invalid_population_is_rejected(self):
        with self.assertRaises(ValueError):
            bbo(sphere, 2, -1, 1, 10, 3, rng=np.random.default_rng(1))

    def test_invalid_bounds_are_rejected(self):
        with self.assertRaises(ValueError):
            bbo(sphere, 2, 1, -1, 10, 8, rng=np.random.default_rng(1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
