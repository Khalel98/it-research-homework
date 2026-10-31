def check_guess(secret, guess):
    if guess > secret:
        return "Ойлаған сан кішірек"
    elif guess < secret:
        return "Ойлаған сан үлкенірек"
    else:
        return "Таптыңыз!"


secret = 42
guesses = [50, 25, 37, 45, 42, 30]
attempts = 0

for guess in guesses:
    attempts += 1
    print(f"{guess}: {check_guess(secret, guess)}")
    if guess == secret:
        print(f"Әрекеттер саны: {attempts}")
        break
