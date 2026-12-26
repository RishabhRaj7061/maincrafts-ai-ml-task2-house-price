# Data Leakage

Leakage happens when information from the test set influences training.

Common sources in this project:

- Fitting imputers, scalers, or encoders on the full dataset before splitting.
- Engineering a feature from the target, such as price per square foot using the actual sale price.
- Selecting features by correlation with price on all rows.

A single `Pipeline` fitted only on training data prevents most of these mistakes.
