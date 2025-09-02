import re
from .utils import get_entropy

class PasswordStrengthChecker:
    def __init__(self):
        self.common_passwords = self._load_common_passwords()
    
    def _load_common_passwords(self):
        # List of common passwords (in a real app, load from a file)
        return {
            'password', '123456', '12345678', '1234', 'qwerty', '12345',
            'dragon', 'baseball', 'football', 'letmein', 'monkey', 'mustang',
            'michael', 'shadow', 'master', 'jennifer', '111111', '2000',
            'jordan', 'superman', 'harley', '1234567', 'freedom', 'matrix'
        }
    
    def check_strength(self, password):
        if not password:
            return {"score": 0, "feedback": ["Password is empty"]}
        
        score = 0
        feedback = []
        
        # Check length
        if len(password) >= 12:
            score += 2
            feedback.append("Good password length")
        elif len(password) >= 8:
            score += 1
            feedback.append("Password should be longer (at least 12 characters recommended)")
        else:
            feedback.append("Password is too short (minimum 8 characters)")
        
        # Check for common passwords
        if password.lower() in self.common_passwords:
            score = 0
            feedback.append("This is a very common password - choose something more unique")
        
        # Check for character variety
        has_upper = bool(re.search(r'[A-Z]', password))
        has_lower = bool(re.search(r'[a-z]', password))
        has_digit = bool(re.search(r'[0-9]', password))
        has_special = bool(re.search(r'[^A-Za-z0-9]', password))
        
        if has_upper:
            score += 1
            feedback.append("Contains uppercase letters")
        else:
            feedback.append("Add uppercase letters for better security")
        
        if has_lower:
            score += 1
            feedback.append("Contains lowercase letters")
        else:
            feedback.append("Add lowercase letters for better security")
        
        if has_digit:
            score += 1
            feedback.append("Contains numbers")
        else:
            feedback.append("Add numbers for better security")
        
        if has_special:
            score += 1
            feedback.append("Contains special characters")
        else:
            feedback.append("Add special characters for better security")
        
        # Check entropy
        entropy = get_entropy(password)
        if entropy > 80:
            score += 2
            feedback.append("High entropy (excellent randomness)")
        elif entropy > 60:
            score += 1
            feedback.append("Moderate entropy (good randomness)")
        else:
            feedback.append("Low entropy (predictable pattern detected)")
        
        # Cap score at 10
        score = min(score, 10)
        
        # Determine strength level
        if score <= 3:
            strength = "Very Weak"
        elif score <= 5:
            strength = "Weak"
        elif score <= 7:
            strength = "Moderate"
        elif score <= 9:
            strength = "Strong"
        else:
            strength = "Very Strong"
        
        return {
            "score": score,
            "strength": strength,
            "feedback": feedback,
            "entropy": entropy
        }