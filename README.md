# Custom F1 and BLEU Scorer: Token Overlap Evaluation in Python

A lightweight Python evaluator that scores generated text against a reference with unigram token F1 and a simplified unigram BLEU with brevity penalty, using only the standard library. Built for RAG answer checks, extractive QA scoring, and teaching overlap metrics without nltk or scikit-learn.

Full write-up: https://muhammadrauf.com/token-f1-bleu-score-python-rag-evaluation/

## Features

- Token F1: precision, recall, and harmonic mean over multiset token overlap
- Simplified BLEU: unigram precision multiplied by a brevity penalty for short predictions
- Multiset overlap via Counter intersection, so repeating a token cannot match more times than the reference uses it
- Tokenizer lowercases and extracts word characters, dropping punctuation
- Empty prediction, empty reference, or zero overlap return 0.0 instead of raising
- evaluate_all returns both scores in one dictionary
- Zero dependencies, Python 3.9 or newer

## Installation

```bash
git clone https://github.com/muhammadrauf786/Custom-F1-Bleu-Scorer.git
cd Custom-F1-Bleu-Scorer
python src/evaluators.py
```

pytest is the only entry in requirements.txt and is optional, because the tests are plain unittest.

## Usage

```python
from src.evaluators import CustomEvaluator

evaluator = CustomEvaluator()
ref = "The quick brown fox jumps over the lazy dog"
print(evaluator.evaluate_all("A quick brown fox jumped over a lazy dog", ref))
# {"f1": 0.6666666666666666, "bleu": 0.6666666666666666}
print(evaluator.evaluate_all("The quick brown fox", ref))
# {"f1": 0.6153846153846153, "bleu": 0.2865047968601901}
```

## Testing

```bash
python -m unittest discover -s tests -v
```

Five tests cover exact match, no match, partial match, the brevity penalty value exp(-1), and empty strings. All five were run and passed during the professional publishing check on 2026-12-27.

## Limitations

- The BLEU here is simplified: unigram precision plus brevity penalty only. Real BLEU uses one to four gram clipped precisions, a geometric mean, and corpus aggregation, usually reported through SacreBLEU. Never compare this number with a published BLEU score
- Word order is invisible: a fully scrambled sentence with the same tokens scores 1.0 on both metrics
- Meaning flips are cheap: adding not to a nine token answer still scores about 0.89 F1, and changing 5 million to 50 million scores 0.75
- One reference only: valid paraphrases are punished, with no maximum over multiple gold answers like SQuAD F1
- Articles are kept as tokens, unlike SQuAD normalization, so scores run slightly lower than SQuAD F1 on the same answers
- No accent folding: accented and plain forms of the same word never match
- Underscores stay inside tokens, so user_id and user id barely match, and contractions split into fragments
- Both empty returns 0.0, and a missing prediction scores the same as a wrong one
- No exact match, no precision and recall breakdown, no dataset aggregation: that glue is yours to write
- Overlap metrics reward copying reference phrasing. Pair them with faithfulness checks and human review for RAG generation quality

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Copyright holder as stated in the LICENSE file.

Maintainer: Muhammad Rauf. Related work: https://muhammadrauf.com/ai-solutions/
