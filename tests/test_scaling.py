"""Scaler behaviour the preprocessing relies on."""

import numpy as np
from sklearn.preprocessing import StandardScaler


def test_scaled_training_data_has_zero_mean():
    data = np.array([[1000, 2], [2000, 4], [3000, 6]], dtype=float)
    scaled = StandardScaler().fit_transform(data)
    assert np.allclose(scaled.mean(axis=0), 0, atol=1e-9)


def test_scaler_uses_training_statistics_only():
    scaler = StandardScaler().fit([[0], [10]])
    assert scaler.transform([[5]])[0, 0] == 0
