# Ridge Regression

Ridge adds an L2 penalty that shrinks coefficients toward zero without removing features.

- Helps when features are correlated, such as total rooms and living area.
- `alpha` controls penalty strength; tune it with cross-validation.
- Scale features first, or the penalty punishes large-unit features unfairly.

A good first upgrade from plain Linear Regression on this dataset.
