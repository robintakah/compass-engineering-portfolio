import unittest
from ai.evaluate import evaluate

class EvaluationTest(unittest.TestCase):
    def test_known_evidence(self):
        self.assertTrue(evaluate({"decision":"supported","evidence_ids":["E1"]},{"E1"}))
    def test_unknown_evidence(self):
        self.assertFalse(evaluate({"decision":"supported","evidence_ids":["unknown"]},{"E1"}))
    def test_abstention(self):
        self.assertTrue(evaluate({"decision":"abstain","evidence_ids":[]},set()))
    def test_invalid_structure(self):
        self.assertFalse(evaluate({"decision":"supported","evidence_ids":[{}]},{"E1"}))
