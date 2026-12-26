"""Log price transform must round-trip exactly."""

import numpy as np


def test_log1p_expm1_round_trip():
    prices = np.array([50_000, 250_000, 1_200_000], dtype=float)
    assert np.allclose(np.expm1(np.log1p(prices)), prices)


def test_log_compresses_large_prices():
    assert np.log1p(1_000_000) - np.log1p(500_000) < np.log1p(100_000)
