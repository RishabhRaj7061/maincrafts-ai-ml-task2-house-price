# Data leakage

- Fit scalers and imputers on training data only.
- Do not use target-derived features that would not exist at prediction time.
- Split before feature selection to avoid optimistic scores.
- Use pipelines so preprocessing stays inside cross-validation folds.
