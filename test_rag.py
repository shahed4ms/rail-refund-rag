import unittest

from rag import answer


class PolicyTests(unittest.TestCase):
    def test_card_refund_cites_matching_passage(self):
        self.assertEqual(
            answer("When will my card refund appear?"),
            "Approved card refunds typically appear within five business days. [REF-04]",
        )

    def test_unknown_question_abstains(self):
        self.assertEqual(answer("Satellite telemetry?"), "No matching policy passage found.")

    def test_question_syntax_is_literal(self):
        self.assertEqual(answer('""" ???'), "No matching policy passage found.")
