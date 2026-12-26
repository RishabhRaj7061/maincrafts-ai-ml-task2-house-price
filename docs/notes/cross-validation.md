# Cross-Validation

A single train/test split can give a lucky or unlucky score.

- K-fold cross-validation trains on K-1 folds and validates on the remaining fold, rotating through all folds.
- Report the mean and standard deviation of the fold scores, not just the best fold.
- Use it for model selection, then confirm once on the held-out test set.

```python
from sklearn.model_selection import cross_val_score
scores = cross_val_score(model, X_train, y_train, cv=5, scoring='neg_mean_absolute_error')
```
