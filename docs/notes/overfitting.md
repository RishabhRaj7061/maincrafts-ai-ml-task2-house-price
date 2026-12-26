# Overfitting

Overfitting is memorising training houses instead of learning price patterns.

- Warning sign: training R2 near 1.0 with much worse test R2.
- Deep trees and small `min_samples_leaf` are common causes here.
- Cross-validation, regularisation, and simpler models are the standard fixes.

Always report test metrics; training metrics alone prove nothing.
