# Crypto Ciphers Toolkit

A robust toolkit for classical cryptographic analysis, implementing Caesar, Vigenère, and XOR ciphers alongside intelligent frequency analysis engines.

## Features
- **Caesar Cipher**: Fast brute-forcing with English word-recognition matching.
- **Vigenère Cipher**: Advanced `Index of Coincidence` key-length deduction avoiding sample-size inflation artifacts, automatically cracking the key and plaintext.
- **XOR**: Multi-byte encryption capability, along with raw hex single-byte cracking.

## Usage
```bash
# Auto crack Vigenere
python3 main.py vigenere --crack "LXFOPVEFRNHR"

# Auto crack Hex-encoded XOR
python3 main.py xor --crack-hex 1a2b3c

# Frequency analysis profiling
python3 main.py freq --text "Hello there!"
```
Runs comprehensively with Python > 3.8. Tested via GitHub Actions using native `pytest`.
