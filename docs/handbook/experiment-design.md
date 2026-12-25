# Experiment design

- Fix the train-test split and random seed before comparing models.
- Fit scalers and imputers on training data only to avoid leakage.
- Use the same features for every model in a comparison round.
- Record R2, MAE, and RMSE together because each penalises errors differently.
- Inspect residuals for the best model instead of trusting one score.
- Note dataset limits: 1990 census data does not reflect current prices.
