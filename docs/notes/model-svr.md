# Support Vector Regression (SVR)

SVR fits a tube around the data and only penalises errors outside that tube.

- Feature scaling is mandatory; distances and margins depend on it.
- `C` trades tube violations against flatness, and `epsilon` sets the tube width.
- Training slows noticeably as rows and encoded columns grow.

Worth including in a comparison, but rarely the winner on tabular housing data.
