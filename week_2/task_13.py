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

sorted_orders = sorted(orders_dicts, key=lambda o: o["amount"], reverse=True)
top3 = sorted_orders[:3]

for o in top3:
    print(f"{o['order_id']}  {o['customer']:<8} {o['product']:<12} {o['amount']:>7}")
