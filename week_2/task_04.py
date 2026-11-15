with open("orders.txt", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

data_lines = lines[1:]

orders = []

for line in data_lines:
    fields = line.split(";")
    fields[6] = int(fields[6])
    fields[7] = int(fields[7])

    orders.append(fields)

print("Бірінші тапсырыс:", orders[0])
print("Соңғы тапсырыс:", orders[-1])
