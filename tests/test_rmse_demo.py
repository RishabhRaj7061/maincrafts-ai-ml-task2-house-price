"""Tests for examples/rmse_demo.py."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from rmse_demo import rmse


def test_perfect_predictions():
    assert rmse([1, 2], [1, 2]) == 0


def test_known_value():
    assert rmse([0, 0], [3, 4]) == pytest.approx(math.sqrt(12.5))


def test_empty_input_raises():
    with pytest.raises(ValueError):
        rmse([], [])
