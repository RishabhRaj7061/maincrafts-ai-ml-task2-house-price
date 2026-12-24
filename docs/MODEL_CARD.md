# Model Card: House Price Prediction

## Intended use

Educational comparison of regression models for predicting house prices from property features. Not intended for real valuation, lending, or investment decisions.

## Models compared

Linear Regression, Decision Tree, Random Forest, and Gradient Boosting. See `docs/RESULTS.md` for MAE, RMSE, and R2 on the held-out test set.

## Limitations

- Trained on a single dataset; performance will not generalise to other cities, time periods, or market conditions.
- Features such as location quality, condition, and market trends are only partially captured.
- Tree-based models cannot extrapolate prices beyond the range seen in training data.

## Evaluation

Models are compared on the same train/test split using MAE, RMSE, and R2. Prefer the model with the best test RMSE, and check MAE for typical absolute error in price units.
