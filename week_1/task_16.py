for email in ["student@mail.kz", "student.mail.kz"]:
    if "@" in email and "." in email:
        print(f"{email}: Мекенжай дұрыс")
    else:
        print(f"{email}: Мекенжай қате")
