with open("orders.txt", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

header = lines[0].split(";")

orders_dicts = []
for line in lines[1:]:
    order = dict(zip(header, line.split(";")))
    order["price"] = int(order["price"])
    order["quantity"] = int(order["quantity"])
    order["amount"] = order["price"] * order["quantity"]
    orders_dicts.append(order)

order_count = {}

for o in orders_dicts:
    name = o["customer"]
    order_count[name] = order_count.get(name, 0) + 1

print(order_count)
print("Ең белсенді клиент:", max(order_count, key=order_count.get))
