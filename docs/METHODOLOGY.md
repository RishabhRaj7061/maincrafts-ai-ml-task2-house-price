# Methodology

1. **EDA** — distributions, correlations with price, missing values, and outliers.
2. **Preprocessing** — handle missing values, encode categorical features, and scale numeric features where the model needs it.
3. **Split** — one fixed train/test split shared by all models.
4. **Models** — Linear Regression (baseline), Decision Tree, Random Forest, Gradient Boosting.
5. **Evaluation** — MAE, RMSE, and R2 on the held-out test set; see `docs/RESULTS.md`.
6. **Interpretation** — compare errors and feature importance; note where tree models beat the linear baseline and why.

Avoid leakage: fit imputers, encoders, and scalers on training data only.
