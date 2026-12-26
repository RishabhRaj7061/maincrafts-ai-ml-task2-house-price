"""5-fold cross-validation scores for a random forest on toy data."""

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score

X = [[i, i % 4] for i in range(60)]
y = [50 + 2 * i + (i % 4) * 10 for i in range(60)]
scores = cross_val_score(
    RandomForestRegressor(n_estimators=50, random_state=42),
    X, y, cv=5, scoring="neg_mean_absolute_error",
)
print("fold MAEs:", -scores)
print("mean MAE:", -scores.mean())
