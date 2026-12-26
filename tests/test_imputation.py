"""Median imputation must use training data only."""

import numpy as np
from sklearn.impute import SimpleImputer


def test_missing_value_filled_with_training_median():
    imputer = SimpleImputer(strategy="median").fit([[1], [3], [100]])
    assert imputer.transform([[np.nan]])[0, 0] == 3


def test_present_values_unchanged():
    imputer = SimpleImputer(strategy="median").fit([[1], [3]])
    assert imputer.transform([[7]])[0, 0] == 7
