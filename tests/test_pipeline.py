"""The scaler+regressor pipeline should fit and predict end to end."""

from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def test_pipeline_predicts_expected_shape():
    model = Pipeline([("scaler", StandardScaler()), ("reg", LinearRegression())])
    model.fit([[1000, 2], [2000, 3], [3000, 4]], [150, 280, 400])
    predictions = model.predict([[1500, 3], [2500, 4]])
    assert predictions.shape == (2,)
    assert predictions[1] > predictions[0]
