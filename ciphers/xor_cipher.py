import string
from .frequency import score_text

def xor_single_byte(data, key):
    """XORs data with a single byte key."""
    if isinstance(data, str):
        data = data.encode()
    return bytes([b ^ key for b in data])

def xor_multi_byte(data, key):
    """XORs data with a repeating multi-byte key."""
    if isinstance(data, str):
        data = data.encode()
    if isinstance(key, str):
        key = key.encode()
    
    result = bytearray()
    for i in range(len(data)):
        result.append(data[i] ^ key[i % len(key)])
    return bytes(result)

def crack_single_byte(data):
    """Brute-forces single-byte XOR and returns results sorted by frequency score."""
    if isinstance(data, str):
        try:
            data = bytes.fromhex(data)
        except ValueError:
            data = data.encode()
            
    results = []
    for key in range(256):
        decrypted = xor_single_byte(data, key)
        try:
            plaintext = decrypted.decode('ascii', errors='ignore')
            # Only score if it looks like semi-readable text
            score = score_text(plaintext)
            results.append({
                'key': key,
                'plaintext': plaintext,
                'score': score
            })
        except:
            continue
            
    # Sort by score (highest is best)
    results.sort(key=lambda x: x['score'], reverse=True)
    return results
