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
            self.assertTrue(np.all(np.asarray(lb) < np.asarray(ub)), msg=name)
            self.assertGreaterEqual(dimension, 2)

    def test_reference_minima_for_classical_benchmarks_f1_to_f13(self):
        cases = {
            "F1": (np.zeros(30), 0.0),
            "F2": (np.zeros(30), 0.0),
            "F3": (np.zeros(30), 0.0),
            "F4": (np.zeros(30), 0.0),
            "F5": (np.ones(30), 0.0),
            "F6": (np.zeros(30), 0.0),
            "F8": (np.full(30, 420.968746), -12569.4866),
            "F9": (np.zeros(30), 0.0),
            "F10": (np.zeros(30), 0.0),
            "F11": (np.zeros(30), 0.0),
            "F12": (np.full(30, -1.0), 0.0),
            "F13": (np.ones(30), 0.0),
        }
        for name, (point, expected) in cases.items():
            objective, *_ = get_benchmark(name)
            self.assertAlmostEqual(objective(point), expected, delta=1e-4, msg=name)

        noisy_quartic, *_ = get_benchmark("F7")
        np.random.seed(20261224)
        noisy_value = noisy_quartic(np.zeros(30))
        self.assertGreaterEqual(noisy_value, 0.0)
        self.assertLess(noisy_value, 1.0)

    def test_reference_minima_for_classical_benchmarks_f14_to_f23(self):
        cases = {
            "F14": (np.array([-32.0, -32.0]), 0.9980038388),
            "F15": (np.array([0.1928, 0.1908, 0.1231, 0.1358]), 0.00030749525),
            "F16": (np.array([0.08984201, -0.7126564]), -1.0316284535),
            "F17": (np.array([-np.pi, 12.275]), 0.3978873577),
            "F18": (np.array([0.0, -1.0]), 3.0),
            "F19": (np.array([0.114614, 0.555649, 0.852547]), -3.8627821478),
            "F20": (
                np.array([
                    0.20168952, 0.15001069, 0.47687398,
                    0.27533243, 0.31165162, 0.65730054,
                ]),
                -3.3223680114,
            ),
            "F21": (np.array([4.0, 4.0, 4.0, 4.0]), -10.1531958510),
            "F22": (np.array([4.0, 4.0, 4.0, 4.0]), -10.4028188369),
            "F23": (np.array([4.0, 4.0, 4.0, 4.0]), -10.5362837262),
        }
        for name, (point, expected) in cases.items():
            objective, *_ = get_benchmark(name)
            self.assertAlmostEqual(objective(point), expected, delta=1e-6, msg=name)

    def test_fixed_dimension_benchmark_domains_match_references(self):
        _, lb16, ub16, dim16 = get_benchmark("F16")
        np.testing.assert_array_equal(lb16, [-3.0, -2.0])
        np.testing.assert_array_equal(ub16, [3.0, 2.0])
        self.assertEqual(dim16, 2)

        _, lb17, ub17, dim17 = get_benchmark("F17")
        np.testing.assert_array_equal(lb17, [-5.0, 0.0])
        np.testing.assert_array_equal(ub17, [10.0, 15.0])
        self.assertEqual(dim17, 2)

        six_hump, *_ = get_benchmark("F16")
        self.assertAlmostEqual(six_hump(np.array([0.08984201, -0.7126564])), -1.0316284535, places=8)
        branin, *_ = get_benchmark("F17")
        self.assertAlmostEqual(branin(np.array([-np.pi, 12.275])), 0.3978873577, places=8)

    def test_hartmann6_matches_published_global_minimum(self):
        objective, lower, upper, dimension = get_benchmark("F20")
        optimum = np.array([
            0.20168952, 0.15001069, 0.47687398,
            0.27533243, 0.31165162, 0.65730054,
        ])
        self.assertEqual(dimension, 6)
        self.assertTrue(np.all(optimum >= lower))
        self.assertTrue(np.all(optimum <= upper))
        self.assertAlmostEqual(objective(optimum), -3.3223680114, places=8)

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
        self.assertEqual(metadata["benchmark_suite"], "classical_23_function_collection")
        self.assertIn("not the CEC 2017", metadata["benchmark_suite_scope_note"])

    def test_invalid_population_is_rejected(self):
        with self.assertRaises(ValueError):
            bbo(sphere, 2, -1, 1, 10, 3, rng=np.random.default_rng(1))

    def test_invalid_bounds_are_rejected(self):
        with self.assertRaises(ValueError):
            bbo(sphere, 2, 1, -1, 10, 8, rng=np.random.default_rng(1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
