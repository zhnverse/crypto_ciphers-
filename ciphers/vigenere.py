import string
from .frequency import chi_squared_score, index_of_coincidence

def encrypt(text, key):
    """Encrypts text using Vigenere cipher."""
    result = ""
    key = key.upper()
    key_idx = 0
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_idx % len(key)]) - ord('A')
            result += chr((ord(char) - start + shift) % 26 + start)
            key_idx += 1
        else:
            result += char
    return result

def decrypt(text, key):
    """Decrypts text using Vigenere cipher."""
    result = ""
    key = key.upper()
    key_idx = 0
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_idx % len(key)]) - ord('A')
            result += chr((ord(char) - start - shift) % 26 + start)
            key_idx += 1
        else:
            result += char
    return result

def find_key_length(ciphertext, max_len=20):
    """Estimates the Vigenère key length by maximising the average Index of Coincidence.

    For the correct key length L, each of the L columns is a Caesar-shifted
    English text, so its IC is close to 0.0667.  Wrong key lengths mix
    different shifts together, pushing IC toward the random value (~0.038).
    We pick the key length that maximises the average IC across all columns,
    then try common sub-lengths to handle multiples.
    """
    clean_text = "".join(c.upper() for c in ciphertext if c.isalpha())
    if not clean_text:
        return 1

    ic_scores = []
    for length in range(1, max_len + 1):
        total_ic = 0.0
        valid_cols = 0
        for i in range(length):
            column = clean_text[i::length]
            if len(column) >= 2:
                total_ic += index_of_coincidence(column)
                valid_cols += 1
        avg_ic = total_ic / valid_cols if valid_cols else 0
        ic_scores.append((length, avg_ic))

    # The IC for the true key length (or its multiples) will spike close to English IC (~0.0667).
    # However, longer multiples often falsely have slightly higher ICs due to smaller sample sizes (variance).
    # We find the max IC, then pick the shortest length that gets very close to it (and is above random).
    if not ic_scores:
        return 1
        
    max_ic = max(score for l, score in ic_scores)
    ic_scores.sort(key=lambda x: x[0])  # sort by length ascending
    
    for length, avg_ic in ic_scores:
        if length > 1 and avg_ic > max(max_ic * 0.85, 0.055):
            return length

    return ic_scores[0][0]


def crack(ciphertext):
    """Automatically cracks Vigenere cipher using frequency analysis."""
    clean_text = "".join(c.upper() for c in ciphertext if c.isalpha())
    if not clean_text:
        return None
    
    key_length = find_key_length(ciphertext)
    key = ""
    for i in range(key_length):
        column = clean_text[i::key_length]
        best_shift = 0
        best_score = float('inf')
        for shift in range(26):
            # Caesar decrypt column
            decrypted_column = "".join(chr((ord(c) - ord('A') - shift) % 26 + ord('A')) for c in column)
            score = chi_squared_score(decrypted_column)
            if score < best_score:
                best_score = score
                best_shift = shift
        key += chr(best_shift + ord('A'))
    
    return {
        'key': key,
        'plaintext': decrypt(ciphertext, key)
    }
