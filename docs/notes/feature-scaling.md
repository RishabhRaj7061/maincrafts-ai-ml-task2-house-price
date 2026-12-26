# Feature Scaling

Linear Regression and KNN are sensitive to feature magnitude, so numeric inputs are standardised before fitting them.

- Tree models (Random Forest, Gradient Boosting) do not need scaling; splits are scale-invariant.
- Fit the scaler on training data only and reuse it for the test set.
- Keep the scaler inside a scikit-learn `Pipeline` so preprocessing and model are saved together.

Skipping scaling mainly hurts KNN here, because distances would be dominated by square-footage.
