"""A scaler + linear model pipeline fitted in one step."""

from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

X = [[1000, 2], [1500, 3], [2000, 3], [2500, 4]]
y = [150, 220, 280, 360]  # price in thousands, illustrative
model = Pipeline([("scaler", StandardScaler()), ("regressor", LinearRegression())])
model.fit(X, y)
print("prediction for 1800 sqft, 3 bed:", model.predict([[1800, 3]]))
