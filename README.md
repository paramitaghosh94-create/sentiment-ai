# Sentiment AI

A tiny, dependency-free sentiment analysis demo written in Python. It classifies
text as **positive**, **negative**, or **neutral** using a small lexicon plus a
few simple rules for negation and intensifiers.

This is a lightweight demo project — great for learning, experimenting, or as a
starting point for something bigger.

## Features

- Zero dependencies (pure Python standard library)
- Handles negation ("not good" → negative)
- Handles intensifiers ("very good" scores higher than "good")
- Simple, readable code and a small test suite

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/sentiment-ai.git
cd sentiment-ai
```

No packages to install — it uses only the standard library.

## Usage

Run the demo:

```bash
python src/sentiment.py
```

Or use it in your own code:

```python
from src.sentiment import classify, score

print(classify("I love this!"))   # positive
print(score("very good"))         # 2.0
```

## Running tests

```bash
python -m pytest tests/
# or, without pytest installed:
python tests/test_sentiment.py
```

## Project structure

```
sentiment-ai/
├── src/
│   ├── __init__.py
│   └── sentiment.py
├── tests/
│   └── test_sentiment.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## License

MIT — see [LICENSE](LICENSE).
