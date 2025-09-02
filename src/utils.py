import re
import string
import random

def get_entropy(password):
    """Calculate password entropy"""
    import math
    
    # Character set size based on password content
    charset = 0
    if any(c in string.ascii_lowercase for c in password):
        charset += 26
    if any(c in string.ascii_uppercase for c in password):
        charset += 26
    if any(c in string.digits for c in password):
        charset += 10
    if any(c in string.punctuation for c in password):
        charset += 32
    
    # Calculate entropy
    entropy = len(password) * math.log2(charset) if charset > 0 else 0
    return entropy