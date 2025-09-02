# 🔐 Password Strength Checker & Generator (Python)

A simple, no-dependency Python tool to **generate strong passwords** and **check password strength**.  
Useful for security enthusiasts, pentesters, and everyday users who want better password hygiene.  

---

## ✨ Features
- ✅ **Password strength checker** (length, variety, entropy, sequences, common password detection)
- ✅ **Password generator** (custom length, character sets, avoid ambiguous characters, multiple outputs)
- ✅ **Entropy estimation** (bits of security)
- ✅ **CLI based** — works in terminal, no external dependencies
- ✅ **Cross-platform** (Windows, Linux, macOS)

---

## 📦 Installation

Clone the repo:
```bash
git clone https://github.com/<your-username>/password-strength-tool.git
cd password-strength-tool
# Generate one password of length 20
python pwtool.py gen -l 20

# Generate 5 passwords, length 18, check their strength
python pwtool.py gen -l 18 --num 5 --check

# Avoid ambiguous characters (Il1O0o, etc.)
python pwtool.py gen -l 16 --avoid-ambiguous
# Check interactively (hidden input)
python pwtool.py check

# Check a given password (and show entropy)
python pwtool.py check -p "MyP@ssw0rd2025!" --show-entropy
# Check interactively (hidden input)
python pwtool.py check
