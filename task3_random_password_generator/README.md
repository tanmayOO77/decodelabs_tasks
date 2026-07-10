# Random Password Generator

**Task 3 — DecodeLabs Industrial Training Kit**

A cryptographically secure random password generator built with Python. Uses `secrets` module for secure randomness and follows NIST SP 800-63-4 (2024) guidelines.

## Features

- Cryptographically secure password generation using `secrets.choice()`
- Configurable password length (4–64 characters)
- Optional special symbols (`@`, `#`, `$`, etc.)
- Entropy calculation to estimate password strength
- NIST 2024 compliance warnings for short passwords

## Requirements

- Python 3.6+
- No external dependencies

## Usage

```bash
python password_generator.py
```

### Example

```
==================================================
 DecodeLabs — Enterprise Random Password Generator
==================================================
Enter desired password length (15-64 recommended): 20
Include special symbols (@, #, $, etc.)? (y/n): y

✅ Your generated password:
   aB3$kL9#mNpQ2&xRwY7!

🔐 Estimated entropy: 131.09 bits
   Strength: Excellent — resistant to modern cracking techniques.
```
