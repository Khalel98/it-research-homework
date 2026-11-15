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

big_orders = [o["order_id"] for o in orders_dicts if o["amount"] > 10000]
almaty_orders = [o["order_id"] for o in orders_dicts if o["city"] == "Almaty"]

print("10 000-нан асатын:", big_orders)
print("Almaty:", almaty_orders)
