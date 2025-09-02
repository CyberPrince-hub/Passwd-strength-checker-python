"""
Password Tool - A package for password strength checking and generation.
"""

__version__ = "1.0.0"
__author__ = "Prince"
__email__ = "princeroy01924@gmail.com"

# Import main classes for easier access
from .checker import PasswordStrengthChecker
from .generator import PasswordGenerator

# Define what gets imported with 'from src import *'
__all__ = ['PasswordStrengthChecker', 'PasswordGenerator']