# Decision Tree

A decision tree splits houses by feature thresholds and predicts the mean price in each leaf.

- Easy to explain: every prediction follows a visible chain of rules.
- A single deep tree overfits badly; limit `max_depth` or `min_samples_leaf`.
- Small data changes can reshape the whole tree, which is why ensembles use many trees.

Useful for intuition, rarely the best-scoring model in this comparison.
