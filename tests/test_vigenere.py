import pytest
from ciphers.vigenere import encrypt, decrypt, crack, find_key_length

def test_vigenere_encrypt_decrypt():
    plaintext = "ATTACKATDAWN"
    key = "LEMON"
    encrypted = encrypt(plaintext, key)
    decrypted = decrypt(encrypted, key)
    
    assert encrypted == "LXFOPVEFRNHR"
    assert decrypted == plaintext

def test_vigenere_crack():
    # Long text to ensure proper statistical distribution
    long_plain = "CRYPTOGRAPHYISTHESTUDYOFSECURECOMMUNICATIONTECHNIQUES" * 4
    key = "HACK"
    encrypted = encrypt(long_plain, key)
    
    detected_length = find_key_length(encrypted)
    assert detected_length == len(key)
    
    crack_result = crack(encrypted)
    assert crack_result is not None
    assert crack_result['key'] == key
    assert crack_result['plaintext'] == long_plain
