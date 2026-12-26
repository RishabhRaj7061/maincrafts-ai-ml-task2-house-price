"""Median-impute a numeric column using training statistics only."""

import numpy as np
from sklearn.impute import SimpleImputer

train = [[1000], [1500], [np.nan], [2500]]
imputer = SimpleImputer(strategy="median").fit(train)
print("training median:", imputer.statistics_)
print(imputer.transform([[np.nan], [1800]]))
