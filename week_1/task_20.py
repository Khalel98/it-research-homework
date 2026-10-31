for year in [2024, 1900, 2000]:
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(f"{year} - кібісе жыл")
    else:
        print(f"{year} - кібісе жыл емес")
