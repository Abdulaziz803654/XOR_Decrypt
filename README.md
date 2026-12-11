# Single-Byte XOR Decryption Tool

A small Python 3 program that decrypts hexadecimal ciphertext encrypted with a **single-byte XOR key**.

## Requirements
- Python 3
- No external packages are required.

## Run
Open a terminal in this folder and run:

```bash
python3 xor_decrypt.py
```

Enter the key as a number from `0` to `255`, then enter the ciphertext as hexadecimal.

Example interaction:

```text
Enter XOR key (0-255): 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357
Decrypted message: astuEC{xor_needs_a_key}
```

The key `42` is decimal 42 (hexadecimal `0x2a`). You can also enter `0x2a`.

## Test with two examples

### Test 1 — challenge ciphertext
- Key: `42`
- Ciphertext: `4b595e5f6f695152455875444f4f4e59754b75414f5357`
- Expected plaintext: `astuEC{xor_needs_a_key}`

### Test 2 — simple example
- Plaintext: `A`
- Key: `1`
- Ciphertext: `40` (because ASCII `A` is `0x41`, and `0x41 XOR 0x01 = 0x40`)
- Expected plaintext: `A`

## How it works
XOR has the property that `(plaintext XOR key) XOR key = plaintext`. The program converts the hexadecimal input into bytes, XORs each byte with the same one-byte key, and decodes the result as UTF-8 for display.

**Limitation:** This program is for single-byte XOR, not repeating-key XOR or multi-byte keys.
