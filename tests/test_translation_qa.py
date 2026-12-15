import unittest

from translation_qa.auditor import audit_translation_pair


class TestTranslationQa(unittest.TestCase):
    def test_valid_hindi_translation_passes_and_dropped_number_fails(self):
        ok = audit_translation_pair("Your order 402 arrives in 2 days.", "आपका ऑर्डर 402 दो दिन 2 में आएगा।", "hindi")
        self.assertTrue(ok["passed"])

        bad = audit_translation_pair("Pay 500 INR today.", "आज भुगतान करें।", "hindi")
        self.assertFalse(bad["numbers_preserved"])
        self.assertFalse(bad["passed"])


if __name__ == "__main__":
    unittest.main()
