#!/usr/bin/env python3
"""
Crypto Ciphers Toolkit
Classical Cryptography + Frequency Analysis
"""

import argparse
import sys
import json

def print_json(data):
    print(json.dumps(data, indent=2, default=str))

def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def cmd_caesar(args):
    from ciphers.caesar import encrypt, decrypt, brute_force
    if args.encrypt:
        result = encrypt(args.encrypt, args.shift)
        section(f"Caesar Encrypt (shift={args.shift})")
        print(f"  Output: {result}")
    elif args.decrypt:
        result = decrypt(args.decrypt, args.shift)
        section(f"Caesar Decrypt (shift={args.shift})")
        print(f"  Output: {result}")
    elif args.brute:
        section("Caesar Brute-Force — Top 5 Candidates")
        results = brute_force(args.brute)[:5]
        for r in results:
            print(f"  Shift {r['shift']:>2} | Score {r['score']:>8.2f} | {r['plaintext'][:80]}")

def cmd_vigenere(args):
    from ciphers.vigenere import encrypt, decrypt, crack
    if args.encrypt and args.key:
        result = encrypt(args.encrypt, args.key)
        section(f"Vigenère Encrypt (key={args.key})")
        print(f"  Output: {result}")
    elif args.decrypt and args.key:
        result = decrypt(args.decrypt, args.key)
        section(f"Vigenère Decrypt (key={args.key})")
        print(f"  Output: {result}")
    elif args.crack:
        section("Vigenère Auto-Crack")
        result = crack(args.crack)
        if result:
            print(f"\n  Key Found: {result['key']}")
            print(f"  Plaintext: {result['plaintext'][:200]}")

def cmd_xor(args):
    from ciphers.xor_cipher import xor_single_byte, xor_multi_byte, crack_single_byte
    if args.encrypt:
        if args.key_byte is not None:
            result = xor_single_byte(args.encrypt.encode(), args.key_byte)
            print(f"  Output:   {result.hex()}")
        elif args.key_str:
            result = xor_multi_byte(args.encrypt.encode(), args.key_str.encode())
            print(f"  Output:   {result.hex()}")
    elif args.crack_hex:
        section("XOR Single-Byte Crack — Top 5 Candidates")
        results = crack_single_byte(args.crack_hex)[:5]
        for r in results:
            print(f"  Key 0x{r['key']:02X} | Score {r['score']:.4f} | {r['plaintext'][:80]}")

def cmd_freq(args):
    from ciphers.frequency import chi_squared_score, index_of_coincidence, get_letter_counts
    text = args.text
    section("Frequency Analysis")
    print(f"  Chi-Squared Score:       {chi_squared_score(text):.4f}")
    print(f"  Index of Coincidence:    {index_of_coincidence(text):.4f}")

def main():
    parser = argparse.ArgumentParser(prog='crypto_ciphers')
    subparsers = parser.add_subparsers(dest='cipher_type', required=True)

    c = subparsers.add_parser('caesar')
    c.add_argument('--encrypt')
    c.add_argument('--decrypt')
    c.add_argument('--brute')
    c.add_argument('--shift', type=int, default=13)
    c.set_defaults(func=cmd_caesar)

    v = subparsers.add_parser('vigenere')
    v.add_argument('--encrypt')
    v.add_argument('--decrypt')
    v.add_argument('--crack')
    v.add_argument('--key')
    v.set_defaults(func=cmd_vigenere)

    x = subparsers.add_parser('xor')
    x.add_argument('--encrypt')
    x.add_argument('--key-byte', type=lambda h: int(h, 0))
    x.add_argument('--key-str')
    x.add_argument('--crack-hex')
    x.set_defaults(func=cmd_xor)

    f = subparsers.add_parser('freq')
    f.add_argument('--text', required=True)
    f.set_defaults(func=cmd_freq)

    args = parser.parse_args()
    args.func(args)

if __name__ == '__main__':
    main()
