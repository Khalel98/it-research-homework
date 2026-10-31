a = 5
b = 5
c = 8

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Тең қабырғалы үшбұрыш")
    elif a == b or b == c or a == c:
        print("Теңбүйірлі үшбұрыш")
    else:
        print("Әртүрлі қабырғалы үшбұрыш")
else:
    print("Мұндай үшбұрыш болмайды")
