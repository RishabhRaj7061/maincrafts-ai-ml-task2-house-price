# Mean Absolute Error (MAE)

MAE is the average absolute difference between predicted and actual price.

- It is in the same units as price, so it reads naturally: 'off by about X on average'.
- It treats every error linearly, unlike RMSE which punishes large misses more.
- Report MAE alongside RMSE; a big gap signals a few very large errors.

```python
from sklearn.metrics import mean_absolute_error
mae = mean_absolute_error(y_test, y_pred)
```
