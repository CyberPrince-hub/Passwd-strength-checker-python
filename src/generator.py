import random
import string

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special = string.punctuation
    
    def generate_password(self, length=12, use_upper=True, use_digits=True, use_special=True):
        if length < 8:
            raise ValueError("Password length should be at least 8 characters")
        
        # Build character set based on requirements
        charset = self.lowercase
        
        if use_upper:
            charset += self.uppercase
        if use_digits:
            charset += self.digits
        if use_special:
            charset += self.special
        
        # Ensure at least one character from each required set
        password_chars = []
        
        # Add at least one lowercase
        password_chars.append(random.choice(self.lowercase))
        
        if use_upper:
            password_chars.append(random.choice(self.uppercase))
        if use_digits:
            password_chars.append(random.choice(self.digits))
        if use_special:
            password_chars.append(random.choice(self.special))
        
        # Fill the rest randomly
        remaining_length = length - len(password_chars)
        for _ in range(remaining_length):
            password_chars.append(random.choice(charset))
        
        # Shuffle the characters
        random.shuffle(password_chars)
        
        return ''.join(password_chars)
    
    def generate_multiple(self, count=5, **kwargs):
        return [self.generate_password(**kwargs) for _ in range(count)]