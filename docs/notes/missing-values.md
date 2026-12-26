# Missing Values

Check for missing values before fitting any model:

```python
print(df.isna().sum().sort_values(ascending=False).head(10))
```

- Numeric gaps: median imputation is a safe baseline because price-related features are skewed.
- Categorical gaps: use an explicit `Missing` category instead of dropping rows, since absence can itself be informative (for example, no garage).
- Fit imputers on the training split only, then apply them to the test split to avoid leakage.
