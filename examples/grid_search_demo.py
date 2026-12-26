"""Small grid search over Ridge alpha using cross-validation."""

from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV

X = [[i, i % 3] for i in range(40)]
y = [100 + 3 * i for i in range(40)]
search = GridSearchCV(Ridge(), {"alpha": [0.1, 1.0, 10.0, 100.0]}, cv=4)
search.fit(X, y)
print("best alpha:", search.best_params_)
print("best CV R2:", search.best_score_)
