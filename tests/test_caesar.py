import pytest
from ciphers.caesar import encrypt, decrypt, brute_force

def test_caesar_encrypt_decrypt():
    # Test normal encryption and decryption
    plaintext = "Hello World123!?"
    shift = 7
    encrypted = encrypt(plaintext, shift)
    decrypted = decrypt(encrypted, shift)
    
    assert encrypted != plaintext
    assert decrypted == plaintext
    assert encrypted.endswith("123!?")  # Special chars remain untouched

def test_caesar_brute_force():
    # The new scoring mechanism heavily favors real words.
    plaintext = "Hello World"
    shifted = encrypt(plaintext, 14)
    results = brute_force(shifted)
    
    # Best guess should be our plaintext
    assert results[0]['plaintext'] == plaintext
    assert results[0]['shift'] == 14
