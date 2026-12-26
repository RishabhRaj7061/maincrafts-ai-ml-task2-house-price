"""Properties any train/test split in this project must satisfy."""

from sklearn.model_selection import train_test_split


def test_split_sizes_and_disjointness():
    rows = list(range(200))
    train, test = train_test_split(rows, test_size=0.2, random_state=42)
    assert len(train) == 160
    assert len(test) == 40
    assert not set(train) & set(test)
    assert sorted(train + test) == rows


def test_split_is_reproducible():
    rows = list(range(50))
    first = train_test_split(rows, test_size=0.2, random_state=7)
    second = train_test_split(rows, test_size=0.2, random_state=7)
    assert first == second
