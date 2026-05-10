# Product Requirements Document (PRD)

**Project Title:** Python Custom Evaluation Metrics (Custom F1 Bleu Scorer)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** ML Engineers, AI Researchers.

## 1. Executive Summary & Objective
Evaluating generated answers against a reference requires specialized metrics. This project implements a lightweight custom evaluator in Python that computes unigram F1 score and a simplified BLEU score. This allows developers to measure RAG accuracy without relying on massive NLP frameworks like `nltk` or `scikit-learn`.

## 2. Core Features & Capabilities
- **Tokenization:** Simple whitespace and punctuation removal tokenization.
- **F1 Scorer:** Calculates precision, recall, and F1 score based on token overlap between generated and reference text.
- **Simplified BLEU Scorer:** Calculates unigram precision with a brevity penalty.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `collections`, `re`, `math`

### 3.1 Required Directory Structure
```text
Custom_F1_Bleu_Scorer/
├── Custom_F1_Bleu_Scorer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── evaluators.py
└── tests/
    └── test_evaluators.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Python ML Evaluation.
- **Commit Strategy:** 
  - `init custom evaluation metrics project`
  - `implement tokenization and F1 scoring`
  - `add simplified BLEU scoring and unit tests`

## 5. Security & Edge Cases
- **Zero Overlap:** Handles division by zero gracefully when precision or recall is 0.
- **Empty Outputs:** Returns 0 scores without crashing on empty generated text.
