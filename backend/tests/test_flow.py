import os
import tempfile
import unittest
from fastapi import HTTPException

os.environ["DATABASE_PATH"] = os.path.join(tempfile.gettempdir(), "voice_saathi_test.db")
from app.main import DB, init_db, bill_for, lang_code, reply, Chat, Pay, assistant, payment

class VoiceSaathiFlowTests(unittest.TestCase):
    def setUp(self):
        if os.path.exists(DB):
            os.remove(DB)
        init_db()

    def test_language_detection_supports_three_languages(self):
        self.assertEqual(lang_code("mr-IN"), "mr")
        self.assertEqual(lang_code("hi-IN"), "hi")
        self.assertEqual(lang_code("en-IN"), "en")

    def test_localized_prompt_is_returned(self):
        self.assertIn("consumer", reply("en", "ask").lower())
        self.assertIn("क्रमांक", reply("mr", "ask"))

    def test_demo_bill_lookup(self):
        bill = bill_for("1234567890")
        self.assertEqual(bill["name"], "Asha Patil")
        self.assertEqual(bill["amount"], 850)
        self.assertIsNone(bill_for("0000000000"))

    def test_assistant_requests_consumer_number(self):
        result = assistant(Chat(message="check my electricity bill", language="en-IN"))
        self.assertEqual(result["next_step"], "COLLECT_NUMBER")

    def test_assistant_returns_bill_for_consumer_number(self):
        result = assistant(Chat(message="1234567890", language="en-IN"))
        self.assertEqual(result["next_step"], "CONFIRM_PAYMENT")
        self.assertEqual(result["bill"]["amount"], 850)

    def test_yes_confirms_but_does_not_skip_payment_endpoint(self):
        result = assistant(Chat(message="yes", language="en-IN", consumer_number="1234567890"))
        self.assertEqual(result["next_step"], "PAYMENT_CONFIRMED")
        self.assertEqual(result["consumer_number"], "1234567890")

    def test_payment_requires_explicit_confirmation(self):
        with self.assertRaises(HTTPException):
            payment(Pay(consumer_number="1234567890", confirmed=False))

    def test_simulated_payment_marks_bill_paid(self):
        result = payment(Pay(consumer_number="1234567890", confirmed=True))
        self.assertTrue(result["simulation"])
        self.assertEqual(result["status"], "SUCCESS")
        self.assertEqual(bill_for("1234567890")["status"], "PAID")

    def test_duplicate_payment_is_rejected(self):
        payment(Pay(consumer_number="9876543210", confirmed=True))
        with self.assertRaises(HTTPException):
            payment(Pay(consumer_number="9876543210", confirmed=True))

if __name__ == "__main__":
    unittest.main()
