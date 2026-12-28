"""Tests for examples/summarize_best_model.py.

Run with either of:

    python -m unittest discover -s tests
    python -m pytest tests/test_summarize_best_model.py
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
EXAMPLE_PATH = REPO_ROOT / "examples" / "summarize_best_model.py"

spec = importlib.util.spec_from_file_location("summarize_best_model", EXAMPLE_PATH)
summary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summary)


def write_csv(directory: str, text: str) -> Path:
    path = Path(directory) / "results.csv"
    path.write_text(text, encoding="utf-8")
    return path


class RankModelsTest(unittest.TestCase):
    def test_ranks_by_r2_then_rmse(self):
        rows = [
            {"Model": "Low", "MAE": 0.50, "RMSE": 0.70, "R2": 0.60},
            {"Model": "Tied, worse RMSE", "MAE": 0.30, "RMSE": 0.45, "R2": 0.85},
            {"Model": "Tied, better RMSE", "MAE": 0.31, "RMSE": 0.44, "R2": 0.85},
        ]
        ranked = summary.rank_models(rows)
        self.assertEqual(
            [row["Model"] for row in ranked],
            ["Tied, better RMSE", "Tied, worse RMSE", "Low"],
        )

    def test_summary_reports_best_runner_up_and_dollar_mae(self):
        rows = [
            {"Model": "Best", "MAE": 0.2929, "RMSE": 0.4422, "R2": 0.8508},
            {"Model": "Second", "MAE": 0.3197, "RMSE": 0.4910, "R2": 0.8160},
        ]
        text = summary.summarise(rows)
        self.assertIn("Best model: Best", text)
        self.assertIn("about $29,290", text)
        self.assertIn("Runner-up: Second", text)
        self.assertIn("0.0348 behind", text)
        self.assertIn("Models compared: 2", text)


class LoadResultsTest(unittest.TestCase):
    def test_parses_metrics_as_floats(self):
        with tempfile.TemporaryDirectory() as directory:
            path = write_csv(
                directory,
                "Model,RMSE,MAE,R2,CV_R2_mean,CV_R2_std\n"
                "Hist Gradient Boosting,0.4422,0.2929,0.8508,0.8367,0.0227\n",
            )
            rows = summary.load_results(path)
        self.assertEqual(rows[0]["Model"], "Hist Gradient Boosting")
        self.assertAlmostEqual(rows[0]["R2"], 0.8508)
        self.assertAlmostEqual(rows[0]["MAE"], 0.2929)

    def test_rejects_missing_column(self):
        with tempfile.TemporaryDirectory() as directory:
            path = write_csv(directory, "Model,MAE,RMSE\nBest,0.29,0.44\n")
            with self.assertRaises(ValueError):
                summary.load_results(path)

    def test_rejects_non_numeric_metric(self):
        with tempfile.TemporaryDirectory() as directory:
            path = write_csv(directory, "Model,MAE,RMSE,R2\nBest,low,0.44,0.85\n")
            with self.assertRaises(ValueError):
                summary.load_results(path)

    def test_rejects_empty_results(self):
        with tempfile.TemporaryDirectory() as directory:
            path = write_csv(directory, "Model,MAE,RMSE,R2\n")
            with self.assertRaises(ValueError):
                summary.load_results(path)


class CommittedResultsTest(unittest.TestCase):
    def test_committed_csv_best_model(self):
        rows = summary.load_results(REPO_ROOT / "model_comparison.csv")
        ranked = summary.rank_models(rows)
        self.assertEqual(len(ranked), 6)
        self.assertEqual(ranked[0]["Model"], "Hist Gradient Boosting")
        self.assertAlmostEqual(ranked[0]["R2"], 0.8508, places=3)
        self.assertGreater(ranked[0]["R2"], ranked[1]["R2"])


if __name__ == "__main__":
    unittest.main()
