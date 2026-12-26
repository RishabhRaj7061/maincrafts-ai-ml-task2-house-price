# K-Nearest Neighbours (KNN)

KNN predicts a house's price from the prices of the K most similar houses.

- Feature scaling is essential, otherwise square footage dominates every distance.
- Small K is noisy; large K oversmooths local price patterns.
- It struggles as dimensionality grows, which matters after one-hot encoding.

KNN is a useful sanity-check baseline, not usually the final model for this dataset.
