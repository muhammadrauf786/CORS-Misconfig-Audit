import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from cors_auditor import check_cors

class TestCORSAuditor(unittest.TestCase):
    def test_check_cors_invalid_url(self):
        # Test an invalid URL to ensure it returns an error rather than crashing
        result = check_cors("http://this-url-is-invalid-and-should-fail.test", "https://evil.com")
        self.assertIn("error", result)

if __name__ == '__main__':
    unittest.main()
