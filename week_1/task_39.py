def circle_info(radius):
    pi = 3.14159
    area = round(pi * radius ** 2, 2)
    length = round(2 * pi * radius, 2)
    return area, length


print(f"circle_info(5) -> {circle_info(5)}")
print(f"circle_info(1) -> {circle_info(1)}")
print(f"circle_info(10) -> {circle_info(10)}")
