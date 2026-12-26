# Hyperparameter Tuning

Tune hyperparameters on training data with cross-validation, never on the test set.

- `GridSearchCV` suits small search spaces; `RandomizedSearchCV` explores wider spaces faster.
- Record the best parameters and the score that selected them in the results file.
- A tuned model that barely beats the default is usually the safer choice.

Re-tuning after seeing test results quietly turns the test set into training data.
