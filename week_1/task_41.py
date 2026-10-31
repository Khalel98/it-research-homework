def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


for s in ["Level", "Was it a car or a cat I saw", "Python"]:
    print(f'is_palindrome("{s}") -> {is_palindrome(s)}')
