"""requirements.txt must list the libraries the notebook imports."""

from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parents[1] / "requirements.txt"


def test_core_libraries_are_listed():
    text = REQUIREMENTS.read_text().lower()
    for package in ("pandas", "numpy", "scikit-learn"):
        assert package in text
