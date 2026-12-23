# AI & ML Task 2 — House Price Prediction (Maincrafts Technology)

**Rishabh Raj** | Feature Engineering, Model Optimization & Performance Comparison

California Housing (20,640 rows), 6 engineered features, Standard vs MinMax scaling, Linear/Ridge/Decision Tree/Random Forest/HistGradientBoosting compared on RMSE, MAE, R², 3-fold CV.

## Best: Hist Gradient Boosting
RMSE **0.4422** | MAE **0.2929** | R² **0.8508** (34.0% RMSE better than linear baseline)

## Files
Notebook, 2-page PDF report, model_comparison.csv, feature_importance.csv, charts (actual_vs_predicted, residuals, feature_importance, model_comparison, eda), best_model.joblib.

## Run
```bash
pip install scikit-learn pandas matplotlib joblib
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

See [docs/RESULTS.md](docs/RESULTS.md) for interpretation and limitations.

## Setup

```bash
pip install -r requirements.txt
jupyter notebook AI_ML_Task2_Model_Comparison.ipynb
```

## Tests

The committed results file is validated by standard-library unit tests:

```bash
python -m unittest discover -s tests -v
```
