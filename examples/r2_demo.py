"""R2 compared with the predict-the-mean baseline."""

from sklearn.metrics import r2_score

actual = [100, 200, 300, 400]
print("good model:", r2_score(actual, [110, 190, 310, 390]))
print("mean baseline:", r2_score(actual, [250, 250, 250, 250]))
print("worse than mean:", r2_score(actual, [400, 300, 200, 100]))
