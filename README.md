# Custom F1 & Bleu Scorer

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a lightweight **Custom Evaluation Metrics Pipeline** in Python. When evaluating generative AI or Retrieval-Augmented Generation (RAG) applications, it is common to compare the model's generated text against a gold-standard reference. This tool provides zero-dependency implementations of Unigram F1 and a simplified BLEU score.

> **White-Hat Educational Disclaimer:** This tool is purely for educational ML engineering demonstration and complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Zero Dependencies:** No need for large `nltk` or `scikit-learn` installations; uses only standard library `collections` and `math`.
- **F1 Score:** Accurately calculates token-overlap Precision, Recall, and Harmonic Mean (F1).
- **Simplified BLEU Score:** Computes unigram precision with a mathematical brevity penalty for short predictions.

## Setup
1. Clone the repository.
2. (Optional) Install `pytest`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test output:
```bash
python src/evaluators.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
