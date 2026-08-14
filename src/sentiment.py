"""A tiny, dependency-free sentiment analyzer.

This is a demo/dummy AI project: it scores text as positive, negative,
or neutral using a small lexicon and a few simple rules (negation and
intensifiers). It's intentionally simple and easy to read.
"""

from __future__ import annotations

POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "wonderful", "love",
    "happy", "fantastic", "awesome", "nice", "best", "brilliant",
    "delightful", "superb", "enjoy", "pleased",
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "horrible", "hate", "sad", "worst",
    "poor", "disappointing", "boring", "ugly", "annoying", "broken",
    "useless", "angry", "frustrated",
}

NEGATIONS = {"not", "no", "never", "n't", "without"}

INTENSIFIERS = {"very", "really", "extremely", "so", "absolutely"}


def _tokenize(text: str) -> list[str]:
    """Lowercase and split text into simple word tokens."""
    cleaned = "".join(ch.lower() if ch.isalnum() or ch == "'" else " " for ch in text)
    return cleaned.split()


def score(text: str) -> float:
    """Return a sentiment score. Positive is >0, negative is <0, neutral is 0."""
    tokens = _tokenize(text)
    total = 0.0
    multiplier = 1.0
    negate = False

    for token in tokens:
        if token in INTENSIFIERS:
            multiplier = 2.0
            continue
        if token in NEGATIONS:
            negate = True
            continue

        value = 0.0
        if token in POSITIVE_WORDS:
            value = 1.0
        elif token in NEGATIVE_WORDS:
            value = -1.0

        if value != 0.0:
            if negate:
                value = -value
            total += value * multiplier

        multiplier = 1.0
        negate = False

    return total


def classify(text: str) -> str:
    """Classify text as 'positive', 'negative', or 'neutral'."""
    result = score(text)
    if result > 0:
        return "positive"
    if result < 0:
        return "negative"
    return "neutral"


if __name__ == "__main__":
    samples = [
        "I love this, it's amazing!",
        "This is a terrible, awful product.",
        "It is not good.",
        "The weather is fine today.",
    ]
    for s in samples:
        print(f"{classify(s):>9}  |  {s}")
