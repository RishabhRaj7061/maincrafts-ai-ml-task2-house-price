# Gradient Boosting

Gradient Boosting builds trees sequentially, each correcting the errors of the previous ensemble.

- `learning_rate` shrinks each tree's contribution; smaller values usually need more trees.
- Shallow trees (`max_depth` around 3) generalise better than deep ones here.
- Often beats Random Forest on tabular data but is more sensitive to hyperparameters.

Tune `learning_rate` and `n_estimators` together with cross-validation, never on the test set.
