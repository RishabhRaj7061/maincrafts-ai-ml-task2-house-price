# R-Squared (R2)

R2 measures how much of the variance in price the model explains.

- 1.0 is perfect; 0.0 means the model is no better than predicting the mean price.
- It can be negative on a test set if predictions are worse than the mean.
- A high R2 can still hide large absolute errors on expensive homes, so pair it with MAE.

```python
from sklearn.metrics import r2_score
r2 = r2_score(y_test, y_pred)
```
