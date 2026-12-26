# Random Forest

Random Forest averages many decision trees trained on bootstrap samples with random feature subsets.

- Captures non-linear effects, such as diminishing returns from extra square footage.
- Needs no feature scaling and handles encoded categories well.
- Provides feature importances for a first look at what drives price.

Watch `n_estimators` and `max_depth`: more trees stabilise predictions but slow training.
