
import unittest
from scanner import analyze_url


class TestURLScanner(unittest.TestCase):

    def test_normal_https_url(self):
        result = analyze_url("https://example.com")

        self.assertEqual(result["risk"], "Low Risk")
        self.assertEqual(result["score"], 0)

    def test_http_url(self):
        result = analyze_url("http://example.com")

        self.assertIn("score", result)
        self.assertIn("risk", result)
        self.assertIn("reasons", result)

    def test_url_with_suspicious_keyword(self):
        result = analyze_url("http://example.com/login")

        self.assertGreater(result["score"], 0)
        self.assertTrue(len(result["reasons"]) > 0)

    def test_empty_url(self):
        result = analyze_url("")

        self.assertEqual(result["risk"], "Invalid")


if __name__ == "__main__":
    unittest.main()
