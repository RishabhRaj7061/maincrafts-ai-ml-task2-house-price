"""Summarise the model-comparison results without re-running the notebook.

Reads ``model_comparison.csv`` from the repository root, ranks the models
by R2 (highest first), and prints the best model together with how far
ahead of the runner-up it is.  Only the standard library is used, so the
script runs even before the notebook dependencies are installed:

    python examples/summarize_best_model.py
    python examples/summarize_best_model.py path/to/model_comparison.csv

Metric values in the CSV are in the California Housing target units
(hundreds of thousands of dollars), so an MAE of 0.2929 is about $29,290.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

REQUIRED_COLUMNS = {"Model", "MAE", "RMSE", "R2"}
DEFAULT_CSV = Path(__file__).resolve().parent.parent / "model_comparison.csv"


def load_results(csv_path: Path) -> list[dict]:
    """Load model results from *csv_path*, converting metrics to floats.

    Raises ValueError if a required column is missing, a metric is not
    numeric, or the file contains no model rows.
    """
    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            raise ValueError(f"Missing required column(s): {sorted(missing)}")
        rows = []
        for line_number, row in enumerate(reader, start=2):
            try:
                rows.append(
                    {
                        "Model": row["Model"].strip(),
                        "MAE": float(row["MAE"]),
                        "RMSE": float(row["RMSE"]),
                        "R2": float(row["R2"]),
                    }
                )
            except (AttributeError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid result on line {line_number}: {row}") from exc
    if not rows:
        raise ValueError(f"No model results found in {csv_path}")
    return rows


def rank_models(rows: list[dict]) -> list[dict]:
    """Return *rows* ranked by R2 descending, breaking ties by lower RMSE."""
    return sorted(rows, key=lambda row: (-row["R2"], row["RMSE"], row["Model"]))


def summarise(rows: list[dict]) -> str:
    """Build a short human-readable summary of the ranked results."""
    ranked = rank_models(rows)
    best = ranked[0]
    lines = [
        f"Best model: {best['Model']}",
        f"  R2   = {best['R2']:.4f}",
        f"  MAE  = {best['MAE']:.4f}  (about ${best['MAE'] * 100_000:,.0f})",
        f"  RMSE = {best['RMSE']:.4f}  (about ${best['RMSE'] * 100_000:,.0f})",
    ]
    if len(ranked) > 1:
        runner_up = ranked[1]
        lines.append(
            f"Runner-up: {runner_up['Model']} "
            f"(R2 = {runner_up['R2']:.4f}, "
            f"{best['R2'] - runner_up['R2']:.4f} behind the best model)"
        )
    lines.append(f"Models compared: {len(ranked)}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    csv_path = Path(args[0]) if args else DEFAULT_CSV
    try:
        rows = load_results(csv_path)
    except (OSError, ValueError) as exc:
        print(f"Could not read results: {exc}", file=sys.stderr)
        return 1
    print(summarise(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
