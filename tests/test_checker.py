import unittest
from src.checker import PasswordStrengthChecker

class TestPasswordChecker(unittest.TestCase):
    def setUp(self):
        self.checker = PasswordStrengthChecker()
    
    def test_empty_password(self):
        result = self.checker.check_strength("")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["strength"], "Very Weak")
    
    def test_common_password(self):
        result = self.checker.check_strength("password")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["strength"], "Very Weak")
    
    def test_strong_password(self):
        result = self.checker.check_strength("StrongP@ssw0rd2023!")
        self.assertGreaterEqual(result["score"], 8)
        self.assertIn("Strong", result["strength"])
    
    def test_length_feedback(self):
        result = self.checker.check_strength("Short1!")
        self.assertIn("too short", result["feedback"][0].lower())

if __name__ == "__main__":
    unittest.main()