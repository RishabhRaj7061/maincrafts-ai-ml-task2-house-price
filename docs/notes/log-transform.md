# Log Transform of Price

House prices are right-skewed: a few expensive homes stretch the distribution.

- Training on `log1p(price)` makes errors relative instead of absolute.
- Predictions must be converted back with `expm1` before computing MAE or RMSE in price units.
- Tree models gain less from this than linear models, but it can still help.

State clearly in results whether metrics were computed in log space or price space.
