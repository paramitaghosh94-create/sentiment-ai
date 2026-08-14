"""Tests for the sentiment analyzer."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.sentiment import classify, score


def test_positive():
    assert classify("I love this, it's amazing!") == "positive"


def test_negative():
    assert classify("This is terrible and awful.") == "negative"


def test_neutral():
    assert classify("The weather is fine today.") == "neutral"


def test_negation_flips_sentiment():
    assert classify("It is not good.") == "negative"


def test_intensifier_increases_magnitude():
    assert score("very good") > score("good")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"PASSED: {name}")
    print("All tests passed.")
