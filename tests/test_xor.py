import pytest
from ciphers.xor_cipher import xor_single_byte, xor_multi_byte, crack_single_byte

def test_xor_single_byte():
    data = b"Secret Message"
    key = 0x5a
    encrypted = xor_single_byte(data, key)
    decrypted = xor_single_byte(encrypted, key)
    
    assert encrypted != data
    assert decrypted == data

def test_xor_multi_byte():
    data = b"Secret Message with a longer string"
    key = b"KEY123"
    encrypted = xor_multi_byte(data, key)
    decrypted = xor_multi_byte(encrypted, key)
    
    assert decrypted == data

def test_xor_single_byte_crack():
    data = b"Hello World"
    key = 0x42
    encrypted = xor_single_byte(data, key)
    
    # Returns best guesses sorted by English likelihood
    results = crack_single_byte(encrypted.hex())
    
    best_guess = results[0]
    assert best_guess['key'] == key
    assert best_guess['plaintext'] == "Hello World"
