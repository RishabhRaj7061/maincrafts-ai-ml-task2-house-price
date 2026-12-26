# Outliers

A few very large or expensive houses can dominate squared-error metrics.

- Plot price against living area first; some 'outliers' are genuine luxury homes.
- Compare metrics with and without the top 1% of prices instead of deleting rows silently.
- Tree models are naturally more robust here than plain Linear Regression.

Document any row removal in the commit that does it, with the rule used.
