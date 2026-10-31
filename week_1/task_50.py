def shift_char(ch, shift):
    if "a" <= ch <= "z":
        base = ord("a")
    elif "A" <= ch <= "Z":
        base = ord("A")
    else:
        return ch
    return chr((ord(ch) - base + shift) % 26 + base)


def encrypt(text, shift):
    result = ""
    for ch in text:
        result += shift_char(ch, shift)
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print(f'encrypt("Hello, World!", 3) -> {encrypt("Hello, World!", 3)}')
print(f'decrypt("Khoor, Zruog!", 3) -> {decrypt("Khoor, Zruog!", 3)}')
