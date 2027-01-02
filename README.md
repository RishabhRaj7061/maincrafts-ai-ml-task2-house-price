# AI & ML Task 2 — House Price Prediction (Maincrafts Technology)

**Rishabh Raj** | Feature Engineering, Model Optimization & Performance Comparison

California Housing (20,640 rows), 6 engineered features, Standard vs MinMax scaling, Linear/Ridge/Decision Tree/Random Forest/HistGradientBoosting compared on RMSE, MAE, R², 3-fold CV.

## Problem statement

Predict California house prices (median house value) from census features, and compare several regression models fairly on the same train/test split and cross-validation so the best model is chosen on evidence, not guesswork.

## Approach

- Data cleaning: checked missing values, duplicates, and target distribution before modelling.
- Feature engineering: added 6 engineered features and compared StandardScaler vs MinMaxScaler where scaling matters.
- Model comparison: Linear Regression, Ridge, Decision Tree, Random Forest, and Hist Gradient Boosting, scored with RMSE, MAE, R2, and 3-fold cross-validation.
- Evaluation: inspected actual-vs-predicted, residuals, and feature importance charts for the best model.

## Best: Hist Gradient Boosting
RMSE **0.4422** | MAE **0.2929** | R² **0.8508** (34.0% RMSE better than linear baseline)

## Files
`AI_ML_Task2_Model_Comparison.ipynb` (notebook), `model_comparison.csv` (results), charts (`actual_vs_predicted.png`, `feature_importance.png`, `residuals.png`), `docs/` (results and methodology notes), `examples/` (runnable examples), and `tests/` (unit tests).

## Run
```bash
pip install -r requirements.txt
jupyter notebook AI_ML_Task2_Model_Comparison.ipynb
```
## Results

| Model | RMSE | MAE | R2 | CV R2 (mean +/- std) |
|---|---:|---:|---:|---:|
| HistGradientBoosting | 0.4422 | 0.2929 | 0.8508 | 0.8405 +/- 0.0031 |
| RandomForest (150 trees) | 0.4910 | 0.3197 | 0.8160 | 0.8069 +/- 0.0028 |
| DecisionTree (depth 10) | 0.5938 | 0.3967 | 0.7309 | 0.6904 +/- 0.0135 |
| LinearRegression + StandardScaler | 0.6700 | 0.4842 | 0.6575 | 0.6575 +/- 0.0204 |
| LinearRegression + MinMaxScaler | 0.6700 | 0.4842 | 0.6575 | 0.6575 +/- 0.0204 |
| Ridge (alpha=1.0) + StandardScaler | 0.6703 | 0.4844 | 0.6571 | 0.6572 +/- 0.0201 |

MAE and RMSE are in the target units ($100k), so the best model's MAE of 0.2929 is about $29,290. See [docs/RESULTS.md](docs/RESULTS.md) for interpretation and limitations.

## Setup

```bash
pip install -r requirements.txt
jupyter notebook AI_ML_Task2_Model_Comparison.ipynb
```

## Tests

To print the best model and runner-up gap from `model_comparison.csv` without re-running the notebook, run `python examples/summarize_best_model.py`. The committed results file and that summary example are validated by standard-library unit tests:

```bash
python -m unittest discover -s tests -v
```
