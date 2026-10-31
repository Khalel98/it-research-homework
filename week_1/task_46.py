def validate_password(password):
    if len(password) < 8:
        return "Құпиясөз кемінде 8 символдан тұруы керек"

    has_digit = False
    has_upper = False
    for ch in password:
        if ch.isdigit():
            has_digit = True
        if ch.isupper():
            has_upper = True

    if not has_digit:
        return "Құпиясөзде цифр болуы керек"
    if not has_upper:
        return "Құпиясөзде бас әріп болуы керек"
    return "Құпиясөз сенімді"


for p in ["abc", "abcdefgh1", "Abcdefgh1", "Abcdefghi"]:
    print(f'validate_password("{p}") -> {validate_password(p)}')
