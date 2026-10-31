def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


primes = [n for n in range(1, 101) if is_prime(n)]
print(primes)
print(f"Жай сандар саны: {len(primes)}")
