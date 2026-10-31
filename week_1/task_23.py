a = 20
b = 4
operation = "/"

if operation == "+":
    print(a + b)
elif operation == "-":
    print(a - b)
elif operation == "*":
    print(a * b)
elif operation == "/":
    if b == 0:
        print("Нөлге бөлуге болмайды")
    else:
        print(a / b)
else:
    print("Белгісіз амал")
