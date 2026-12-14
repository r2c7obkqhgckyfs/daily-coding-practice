# Day 13 — Caesar Cipher

Date: 2026-12-14

A small Python exercise: encrypt a message by shifting every letter
a fixed number of positions in the alphabet, and decrypt it by
shifting back.

## How it works

`caesar(text, shift)` walks the string character by character.
Lowercase and uppercase letters are shifted within their own
alphabet using modulo arithmetic, so `z` wraps back to `a`; the
shift itself is also taken modulo 26, so shifting by 29 is the same
as shifting by 3. Digits, spaces and punctuation pass through
unchanged. `encrypt` shifts forward, `decrypt` shifts backward by
the same amount, so `decrypt(encrypt(text, k), k) == text`.

## Run it

```sh
python3 day-13/caesar_cipher.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then encrypts and decrypts an example message.
