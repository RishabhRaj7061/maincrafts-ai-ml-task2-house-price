"""Show how RMSE punishes one large miss more than MAE does."""

import math


def rmse(actual, predicted):
    if len(actual) != len(predicted) or not actual:
        raise ValueError("actual and predicted must be non-empty and equal length")
    return math.sqrt(sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual))


if __name__ == "__main__":
    actual = [100, 200, 300]
    print("even errors:", rmse(actual, [110, 210, 310]))
    print("one big miss:", rmse(actual, [100, 200, 330]))
