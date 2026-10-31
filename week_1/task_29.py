numbers = [34, 12, 89, 5, 67, 23]
largest = numbers[0]
index = 0

for i in range(1, len(numbers)):
    if numbers[i] > largest:
        largest = numbers[i]
        index = i

print(f"Ең үлкен элемент: {largest}")
print(f"Индексі: {index}")
