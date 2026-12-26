# Reproducibility Checklist

Before publishing new results, confirm:

- [ ] `random_state` is set for the split and every stochastic model.
- [ ] `requirements.txt` matches the environment that produced the numbers.
- [ ] The notebook runs top to bottom without manual edits.
- [ ] `model_comparison.csv` was regenerated in the same run as the plots.
- [ ] The commit message says what changed in the methodology.
