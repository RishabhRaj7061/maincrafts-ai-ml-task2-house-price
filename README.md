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
