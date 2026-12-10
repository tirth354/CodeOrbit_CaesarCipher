# Task 2 – Caesar Cipher Encryption Tool

**Internship:** CodeOrbit Tech – Cyber Security Internship  
**Language:** Python 3

## Objective
Create a command-line tool that encrypts and decrypts text using the Caesar cipher with a user-provided shift key.

## Features
- Supports encryption and decryption.
- Accepts a shift key from 0 to 25 (other whole numbers are normalized modulo 26).
- Preserves uppercase and lowercase letters.
- Leaves spaces, numbers, and punctuation unchanged.
- Validates the selected mode and numeric shift key.

## Requirements
- Python 3.8 or later
- No external Python packages are required.

## How to run
1. Open a terminal in this project folder.
2. Run:

   ```bash
   python caesar_cipher.py
   ```

   On some systems, use `python3` instead of `python`.

## Example – Encryption
```text
=============================================
        CAESAR CIPHER ENCRYPTION TOOL
=============================================
Choose mode (encrypt/decrypt): encrypt
Enter your message: computersecurity
Enter shift key (0-25): 5

Encrypted message: htruzyjwxjhzwnyd
```

## Example – Decryption
```text
=============================================
        CAESAR CIPHER ENCRYPTION TOOL
=============================================
Choose mode (encrypt/decrypt): decrypt
Enter your message: htruzyjwxjhzwnyd
Enter shift key (0-25): 5

Decrypted message: computersecurity
```

## How it works
Each alphabetic character is shifted forward by the key during encryption and backward during decryption. The calculation wraps around the alphabet using modulo 26. Non-letter characters are copied unchanged.

## Screenshot
See `screenshots/caesar_cipher_output.png` for an example terminal output.

## Security note
The Caesar cipher is a historical substitution cipher and is not secure for protecting real or sensitive information. It is included for learning purposes only.

## Author
Add your name, college, and enrollment number here before submission.
