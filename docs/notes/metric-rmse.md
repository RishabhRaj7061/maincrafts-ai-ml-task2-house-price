# Root Mean Squared Error (RMSE)

RMSE squares each error before averaging, then takes the square root.

- Large misses hurt much more than small ones, which suits price prediction where a huge miss is costly.
- It is always at least as large as MAE for the same predictions.
- Compare RMSE across models only on the identical test split.

```python
from sklearn.metrics import mean_squared_error
rmse = mean_squared_error(y_test, y_pred) ** 0.5
```
