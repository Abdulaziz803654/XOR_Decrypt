#!/usr/bin/env python3
"""
Single-byte XOR decryption tool.

The key is entered as a decimal number from 0 to 255.
The ciphertext must be hexadecimal bytes.
"""

def main():
    # Ask the user for the one-byte XOR key.
    key_text = input("Enter XOR key (0-255): ").strip()
    key = int(key_text, 0)  # Accepts decimal, or prefixes such as 0x2a.
    if not 0 <= key <= 255:
        raise ValueError("The XOR key must be between 0 and 255.")

    # Ask for hexadecimal ciphertext and convert it into raw bytes.
    ciphertext_hex = input("Enter ciphertext (HEX): ").strip()
    ciphertext = bytes.fromhex(ciphertext_hex)

    # XOR every ciphertext byte with the same single-byte key.
    plaintext = bytes(byte ^ key for byte in ciphertext)

    # Display readable text. Replacement characters show invalid UTF-8 bytes.
    print("Decrypted message:", plaintext.decode("utf-8", errors="replace"))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Input error:", error)
