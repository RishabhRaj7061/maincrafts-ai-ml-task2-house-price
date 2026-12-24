# Train-Test Splitting

Honest evaluation needs unseen data.

- Split before fitting imputers or scalers.
- Use a fixed random seed for reproducibility.
- Consider location-based splits for generalisation.
- Keep the test set untouched during tuning.
- Report split sizes with every result.
