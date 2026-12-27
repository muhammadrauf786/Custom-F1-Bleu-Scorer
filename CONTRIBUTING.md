# Contributing

Thanks for your interest in Custom F1 and BLEU Scorer.

## Setup

- Python 3.9 or newer
- Clone the repo and run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for metric definition, tokenization, or API shape changes.
- Every behaviour change needs tests, including negation, number change, word order scrambling, accents, contractions, and empty inputs.
- Metric claims need a worked example with the expected score computed by hand.
- Standard library only unless a dependency is clearly justified.
- One focused change per pull request, with test output in the description.
