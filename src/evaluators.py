import re
import math
from collections import Counter
from typing import List, Dict

class CustomEvaluator:
    def _tokenize(self, text: str) -> List[str]:
        """Simple tokenization removing punctuation and lowercasing."""
        if not text:
            return []
        text = text.lower()
        # Keep alphanumeric
        tokens = re.findall(r'\b\w+\b', text)
        return tokens

    def f1_score(self, prediction: str, reference: str) -> float:
        """
        Calculates Unigram F1 score between prediction and reference.
        """
        pred_tokens = self._tokenize(prediction)
        ref_tokens = self._tokenize(reference)

        if not pred_tokens or not ref_tokens:
            return 0.0

        common = Counter(pred_tokens) & Counter(ref_tokens)
        num_same = sum(common.values())

        if num_same == 0:
            return 0.0

        precision = 1.0 * num_same / len(pred_tokens)
        recall = 1.0 * num_same / len(ref_tokens)
        
        f1 = (2 * precision * recall) / (precision + recall)
        return f1

    def bleu_score(self, prediction: str, reference: str) -> float:
        """
        Calculates a simplified Unigram BLEU score with brevity penalty.
        """
        pred_tokens = self._tokenize(prediction)
        ref_tokens = self._tokenize(reference)

        if not pred_tokens or not ref_tokens:
            return 0.0

        common = Counter(pred_tokens) & Counter(ref_tokens)
        num_same = sum(common.values())

        if num_same == 0:
            return 0.0

        # Unigram precision
        precision = 1.0 * num_same / len(pred_tokens)

        # Brevity penalty
        bp = 1.0
        if len(pred_tokens) < len(ref_tokens):
            bp = math.exp(1 - float(len(ref_tokens)) / len(pred_tokens))

        return bp * precision

    def evaluate_all(self, prediction: str, reference: str) -> Dict[str, float]:
        """
        Returns all evaluation metrics in a dictionary.
        """
        return {
            "f1": self.f1_score(prediction, reference),
            "bleu": self.bleu_score(prediction, reference)
        }

if __name__ == "__main__":
    evaluator = CustomEvaluator()
    ref = "The quick brown fox jumps over the lazy dog"
    pred1 = "A quick brown fox jumped over a lazy dog"
    pred2 = "The quick brown fox"

    print(f"Reference: {ref}")
    print(f"Pred1: {pred1}")
    print(f"Metrics 1: {evaluator.evaluate_all(pred1, ref)}\n")

    print(f"Pred2: {pred2}")
    print(f"Metrics 2: {evaluator.evaluate_all(pred2, ref)}")
