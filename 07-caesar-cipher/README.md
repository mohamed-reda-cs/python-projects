# Caesar Cipher (مشفّر قيصر)

Encrypts a message with the Caesar cipher.

## What it does

`encrypt(text, key)` shifts every letter forward by `key` positions:

- uppercase and lowercase letters are handled separately,
- the shift wraps around the alphabet using `% 26`,
- spaces, digits and punctuation are passed through unchanged.

## Concepts

Functions, loops over strings, `ord()` / `chr()`, modulo arithmetic, ASCII
ranges, string building.

## How to run

```
python3 caesar_cipher.py
```

Example:

```
Enter your message: Hello, World!
Enter key (number): 3
Encrypted: Khoor, Zruog!
```

Known limitation: `int(input(...))` raises an error if the key is not a number.
Wrapping the input in a `try / except` or a validation loop would fix it.
