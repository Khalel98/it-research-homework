def fibonacci(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


print(f"fibonacci(10) -> {fibonacci(10)}")
print(f"fibonacci(1) -> {fibonacci(1)}")
print(f"fibonacci(0) -> {fibonacci(0)}")
