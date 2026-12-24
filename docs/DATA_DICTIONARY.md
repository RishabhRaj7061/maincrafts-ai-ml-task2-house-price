# Data Dictionary

Typical columns in a house-price dataset and how to treat them. Confirm exact names against the dataset in this repo before use.

| Column | Type | Notes |
| --- | --- | --- |
| price | numeric | Target variable; check currency/units and outliers |
| area / sqft | numeric | Living area; usually strongly correlated with price |
| bedrooms, bathrooms | numeric | Counts; watch for unrealistic values |
| location | categorical | One-hot or target encode; rare categories may overfit |
| age / year built | numeric | Derive house age from year built if needed |
| furnishing / condition | categorical | Ordinal encoding may fit better than one-hot |

Document any column you drop and why, especially identifier columns that leak the target.
