import string
from .frequency import chi_squared_score

def encrypt(text, shift):
    """Encrypts text using Caesar cipher."""
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

def decrypt(text, shift):
    """Decrypts text using Caesar cipher."""
    return encrypt(text, -shift)

def brute_force(ciphertext):
    """Tries all 26 shifts and returns results sorted by chi-squared score."""
    results = []
    for shift in range(26):
        plaintext = decrypt(ciphertext, shift)
        score = chi_squared_score(plaintext)
        results.append({
            'shift': shift,
            'plaintext': plaintext,
            'score': score
        })
    
    # Sort by chi-squared score (lowest is best)
    results.sort(key=lambda x: x['score'])
    return results
