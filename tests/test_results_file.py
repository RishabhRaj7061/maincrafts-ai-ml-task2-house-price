"""The committed comparison table must stay readable and non-empty."""

from pathlib import Path

import pandas as pd

RESULTS = Path(__file__).resolve().parents[1] / "model_comparison.csv"


def test_results_file_exists_and_has_rows():
    results = pd.read_csv(RESULTS)
    assert len(results) >= 1
    assert len(results.columns) >= 2


def test_results_have_no_fully_empty_columns():
    results = pd.read_csv(RESULTS)
    assert not results.isna().all().any()
