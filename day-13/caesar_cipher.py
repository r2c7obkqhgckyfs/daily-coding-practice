"""Day 13: Caesar cipher.

Shift every letter in a message by a fixed number of positions in
the alphabet to encrypt it; shift back by the same amount to
decrypt. Case is preserved and non-letters are left unchanged.

Run it:
    python3 day-13/caesar_cipher.py
"""


def caesar(text: str, shift: int) -> str:
    """Shift letters in text by shift positions (wrapping around)."""
    shift %= 26
    result = []
    for char in text:
        if "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(char)
    return "".join(result)


def encrypt(text: str, shift: int) -> str:
    return caesar(text, shift)


def decrypt(text: str, shift: int) -> str:
    return caesar(text, -shift)


def main() -> None:
    message = "Hello, World!"
    encrypted = encrypt(message, 3)
    print(message, "->", encrypted, "->", decrypt(encrypted, 3))


if __name__ == "__main__":
    assert encrypt("abc", 3) == "def"
    assert encrypt("xyz", 3) == "abc"
    assert encrypt("Hello, World!", 3) == "Khoor, Zruog!"
    assert encrypt("abc", 0) == "abc"
    assert encrypt("abc", 26) == "abc"
    assert encrypt("abc", 29) == "def"
    assert decrypt("Khoor, Zruog!", 3) == "Hello, World!"
    assert decrypt(encrypt("Attack at dawn!", 7), 7) == "Attack at dawn!"
    assert encrypt("a1b2", 1) == "b1c2"
    print("All tests passed.")
    main()
