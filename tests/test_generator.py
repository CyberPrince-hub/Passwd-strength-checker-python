import unittest
import re
from src.generator import PasswordGenerator

class TestPasswordGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = PasswordGenerator()
    
    def test_password_length(self):
        password = self.generator.generate_password(length=15)
        self.assertEqual(len(password), 15)
    
    def test_password_contains_required_chars(self):
        password = self.generator.generate_password(use_upper=True, use_digits=True, use_special=True)
        
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertTrue(any(c in self.generator.special for c in password))
    
    def test_multiple_passwords(self):
        passwords = self.generator.generate_multiple(count=3, length=10)
        self.assertEqual(len(passwords), 3)
        
        for password in passwords:
            self.assertEqual(len(password), 10)

if __name__ == "__main__":
    unittest.main()