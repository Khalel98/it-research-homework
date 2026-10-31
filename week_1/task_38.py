def is_even(n):
    return n % 2 == 0


for n in [3, 8, 11, 20, 7]:
    if is_even(n):
        print(f"{n} - жұп сан")
    else:
        print(f"{n} - тақ сан")
