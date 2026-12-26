"""Log-transform prices and convert predictions back to price units."""

import numpy as np

prices = np.array([100_000, 250_000, 900_000], dtype=float)
log_prices = np.log1p(prices)
print("log prices:", log_prices)
print("round trip:", np.expm1(log_prices))
assert np.allclose(np.expm1(log_prices), prices)
