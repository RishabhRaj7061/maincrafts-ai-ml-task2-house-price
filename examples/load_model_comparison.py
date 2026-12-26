"""Print the saved model-comparison table sorted by MAE if present."""

from pathlib import Path

import pandas as pd


def main() -> None:
    path = Path(__file__).resolve().parents[1] / "model_comparison.csv"
    results = pd.read_csv(path)
    print(results.to_string(index=False))
    mae_columns = [c for c in results.columns if "mae" in c.lower()]
    if mae_columns:
        best = results.sort_values(mae_columns[0]).iloc[0]
        print(f"\nLowest {mae_columns[0]}: {best.iloc[0]}")


if __name__ == "__main__":
    main()
