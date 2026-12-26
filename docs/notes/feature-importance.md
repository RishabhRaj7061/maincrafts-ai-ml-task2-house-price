# Feature Importance

Tree models report how much each feature reduced impurity across splits.

- Importance is relative, not causal: a correlated feature can steal credit from another.
- One-hot columns split one category's importance across many small values.
- Permutation importance on the test set is a more honest check of what the model relies on.

Use `feature_importance.png` for discussion, not as proof of what causes higher prices.
