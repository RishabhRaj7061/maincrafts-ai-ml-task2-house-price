"""Tests for examples/mae_demo.py."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from mae_demo import mean_absolute_error


def test_perfect_predictions_have_zero_error():
    assert mean_absolute_error([1, 2, 3], [1, 2, 3]) == 0


def test_known_value():
    assert mean_absolute_error([100, 200], [110, 190]) == 10


def test_length_mismatch_raises():
    with pytest.raises(ValueError):
        mean_absolute_error([1], [1, 2])
