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

customer_products = {}

for o in orders_dicts:
    customer_products.setdefault(o["customer"], []).append(o["product"])

for name, items in customer_products.items():
    print(name, "-", ", ".join(items))
