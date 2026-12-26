# Train/Test Split

The comparison holds out 20% of rows for testing and trains on the remaining 80%.

- A fixed `random_state` makes the split reproducible across runs.
- The test set is only used for final metric reporting, never for fitting scalers or encoders.
- Because prices are skewed, check that both splits have a similar price range before trusting a metric gap.

If the split changes, every reported metric must be regenerated; old and new numbers are not comparable.
