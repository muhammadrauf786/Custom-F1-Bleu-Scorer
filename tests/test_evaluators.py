import unittest
from src.evaluators import CustomEvaluator

class TestEvaluators(unittest.TestCase):
    def setUp(self):
        self.evaluator = CustomEvaluator()

    def test_f1_exact_match(self):
        ref = "hello world"
        pred = "hello world"
        self.assertEqual(self.evaluator.f1_score(pred, ref), 1.0)

    def test_f1_no_match(self):
        ref = "hello world"
        pred = "foo bar"
        self.assertEqual(self.evaluator.f1_score(pred, ref), 0.0)

    def test_f1_partial_match(self):
        # ref = "hello world", pred = "hello there"
        # precision = 1/2, recall = 1/2 -> f1 = 0.5
        ref = "hello world"
        pred = "hello there"
        self.assertEqual(self.evaluator.f1_score(pred, ref), 0.5)

    def test_bleu_brevity_penalty(self):
        ref = "a b c d e f"
        pred = "a b c"
        # precision = 3/3 = 1.0
        # bp = exp(1 - 6/3) = exp(-1)
        import math
        expected_bp = math.exp(-1)
        self.assertAlmostEqual(self.evaluator.bleu_score(pred, ref), expected_bp, places=4)

    def test_empty_string(self):
        self.assertEqual(self.evaluator.f1_score("", "test"), 0.0)
        self.assertEqual(self.evaluator.bleu_score("test", ""), 0.0)

if __name__ == "__main__":
    unittest.main()
