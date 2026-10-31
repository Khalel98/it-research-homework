numbers = [12, -5, 8, 0, -3, 17, 4, 0, -9]
positive = 0
negative = 0
zeros = 0

for n in numbers:
    if n > 0:
        positive += 1
    elif n < 0:
        negative += 1
    else:
        zeros += 1

print(f"Оң сандар: {positive}")
print(f"Теріс сандар: {negative}")
print(f"Нөлдер: {zeros}")
