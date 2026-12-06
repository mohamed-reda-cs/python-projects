# Caesar Decryption (فك تشفير قيصر)

The reverse of the Caesar cipher: restores a message encrypted with a known key.

## What it does

`decrypt(text, key)` uses the same logic as encryption but subtracts the key
instead of adding it, and `% 26` keeps the result inside the alphabet.
Letters keep their case; spaces and symbols are left alone.

## Concepts

Functions, `ord()` / `chr()`, negative shifts with `% 26`, string building.

## How to run

```
python3 caesar_decryption.py
```

Example:

```
Enter the encrypted message: Khoor, Zruog!
Enter the key: 3
Decrypted: Hello, World!
```

Related: `07-caesar-cipher` encrypts; this program undoes it.
