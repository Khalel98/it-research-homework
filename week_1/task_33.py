items = [3, 7, 3, 1, 9, 7, 1, 5]
unique = []

for item in items:
    if item not in unique:
        unique.append(item)

print(unique)
