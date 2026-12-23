"""Validate the committed model-comparison results.

Run from the repository root with:
    python -m unittest discover -s tests -v

Uses only the standard library, so it works without installing
the notebook dependencies.
"""

import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "model_comparison.csv"
EXPECTED_COLUMNS = {"Model", "RMSE", "MAE", "R2", "CV_R2_mean", "CV_R2_std"}


def load_rows():
    with RESULTS.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


class TestModelComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.columns, cls.rows = load_rows()

    def test_expected_columns_present(self):
        self.assertTrue(EXPECTED_COLUMNS.issubset(set(self.columns or [])))

    def test_all_six_models_reported(self):
        self.assertEqual(len(self.rows), 6)
        self.assertEqual(len({row["Model"] for row in self.rows}), 6)

    def test_metrics_are_valid_numbers(self):
        for row in self.rows:
            with self.subTest(model=row["Model"]):
                self.assertGreater(float(row["RMSE"]), 0)
                self.assertGreater(float(row["MAE"]), 0)
                # RMSE is never smaller than MAE for the same predictions.
                self.assertGreaterEqual(float(row["RMSE"]), float(row["MAE"]))
                self.assertLessEqual(float(row["R2"]), 1.0)
                self.assertGreaterEqual(float(row["CV_R2_std"]), 0)

    def test_best_model_is_hist_gradient_boosting(self):
        best = max(self.rows, key=lambda row: float(row["R2"]))
        self.assertEqual(best["Model"], "HistGradientBoosting")
        self.assertAlmostEqual(float(best["R2"]), 0.8508, places=4)

    def test_rows_sorted_by_r2_descending(self):
        r2_values = [float(row["R2"]) for row in self.rows]
        self.assertEqual(r2_values, sorted(r2_values, reverse=True))


if __name__ == "__main__":
    unittest.main()
