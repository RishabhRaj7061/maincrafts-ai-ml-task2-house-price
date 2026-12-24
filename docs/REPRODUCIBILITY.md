# Reproducibility

## Environment

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python src/main.py
```

Or open the notebook in `notebooks/` and run all cells top to bottom.

## Determinism

- Fix random seeds (`random_state`) for the train/test split and tree-based models so results are comparable across runs.
- Use the same split for every model; only the estimator should change.
- Record MAE, RMSE, and R2 in `docs/RESULTS.md` after each experiment.

## Data

Keep the raw dataset unchanged; do cleaning and feature engineering in code so the pipeline can be rerun from scratch.
