import unittest

from checker import check_answer
from examples import EXAMPLES, REFERENCE


class CheckerTests(unittest.TestCase):
    def test_examples(self):
        for case in EXAMPLES:
            with self.subTest(case=case["name"]):
                results = check_answer(REFERENCE, case["answer"])
                self.assertEqual([r["verdict"] for r in results], case["expected"])
                for result in results:
                    if result["verdict"] in ("supported", "contradicted"):
                        self.assertIn(result["evidence"], REFERENCE)

    def test_contractions_and_negation(self):
        policy = "Fees are not refundable."
        self.assertEqual(check_answer(policy, "Fees aren't refundable.")[0]["verdict"], "supported")
        self.assertEqual(check_answer(policy, "Fees are refundable.")[0]["verdict"], "contradicted")

    def test_empty_and_invalid_inputs(self):
        self.assertEqual(check_answer("Policy.", ""), [])
        self.assertEqual(check_answer("", "Free shipping.")[0]["verdict"], "not_supported")
        with self.assertRaises(TypeError):
            check_answer(None, "Answer")


if __name__ == "__main__":
    unittest.main()
