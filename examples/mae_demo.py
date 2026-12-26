"""Show how MAE is computed, with a tiny hand-checkable example."""


def mean_absolute_error(actual, predicted):
    """Return the average absolute difference between two sequences."""
    if len(actual) != len(predicted) or not actual:
        raise ValueError("actual and predicted must be non-empty and equal length")
    return sum(abs(a - p) for a, p in zip(actual, predicted)) / len(actual)


if __name__ == "__main__":
    print(mean_absolute_error([100, 200, 300], [110, 190, 330]))  # 16.666...
