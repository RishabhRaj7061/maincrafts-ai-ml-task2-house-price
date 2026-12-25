# SVR notes

- Scale features before fitting SVR or distances will dominate.
- Tune C and epsilon on validation data, not the test set.
- Expect slower training than tree models on larger datasets.
- Compare against the linear baseline before keeping SVR.
