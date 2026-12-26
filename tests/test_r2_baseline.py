"""R2 reference points used when reading the comparison table."""

from sklearn.metrics import r2_score

ACTUAL = [100, 200, 300, 400]


def test_perfect_model_scores_one():
    assert r2_score(ACTUAL, ACTUAL) == 1.0


def test_mean_baseline_scores_zero():
    assert r2_score(ACTUAL, [250] * 4) == 0.0


def test_reversed_predictions_score_negative():
    assert r2_score(ACTUAL, [400, 300, 200, 100]) < 0
