
import unittest
from email_scanner import analyze_email


class TestEmailScanner(unittest.TestCase):

    def test_normal_email(self):
        result = analyze_email(
            "Hello, please find the meeting notes attached."
        )

        self.assertEqual(result["risk"], "Low Risk")

    def test_urgent_email(self):
        result = analyze_email(
            "URGENT! Act immediately or your account will be suspended."
        )

        self.assertGreater(result["score"], 0)

    def test_password_request(self):
        result = analyze_email(
            "Please provide your password and bank details."
        )

        self.assertGreater(result["score"], 0)

    def test_email_with_link(self):
        result = analyze_email(
            "Click here: http://example.com/login"
        )

        self.assertGreater(result["score"], 0)

    def test_empty_email(self):
        result = analyze_email("")

        self.assertEqual(result["risk"], "Invalid")


if __name__ == "__main__":
    unittest.main()
