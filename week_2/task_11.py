with open("orders.txt", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

header = lines[0].split(";")
data_lines = lines[1:]

orders = []
for line in data_lines:
    fields = line.split(";")
    fields[6] = int(fields[6])
    fields[7] = int(fields[7])
    orders.append(fields)

orders_dicts = []

for order in orders:
    order_dict = dict(zip(header, order))
    order_dict["amount"] = order_dict["price"] * order_dict["quantity"]
    orders_dicts.append(order_dict)

print(orders_dicts[0])
print(len(orders_dicts))
