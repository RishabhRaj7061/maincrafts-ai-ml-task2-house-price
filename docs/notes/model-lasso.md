# Lasso Regression

Lasso adds an L1 penalty that can drive some coefficients exactly to zero.

- This performs built-in feature selection, useful after one-hot encoding creates many columns.
- With correlated features it tends to keep one and drop the rest, which can look arbitrary.
- Scale features before fitting, and tune `alpha` by cross-validation.

Compare the surviving features with Random Forest importances as a sanity check.
