"""One-hot encoding must survive unseen categories at predict time."""

from sklearn.preprocessing import OneHotEncoder


def test_unseen_category_encodes_to_zeros():
    encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    encoder.fit([["North"], ["South"]])
    assert encoder.transform([["West"]]).tolist() == [[0.0, 0.0]]


def test_known_category_has_single_one():
    encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    encoder.fit([["North"], ["South"]])
    assert encoder.transform([["North"]]).sum() == 1
