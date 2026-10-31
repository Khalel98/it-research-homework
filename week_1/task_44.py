def stats(numbers):
    if not numbers:
        return None
    smallest = numbers[0]
    largest = numbers[0]
    total = 0
    for n in numbers:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
        total += n
    return smallest, largest, total / len(numbers)


print(f"stats([4, 9, 1, 7, 4]) -> {stats([4, 9, 1, 7, 4])}")
print(f"stats([]) -> {stats([])}")
print(f"stats([-3, 10]) -> {stats([-3, 10])}")
