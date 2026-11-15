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

category_revenue = {}

for o in orders_dicts:
    cat = o["category"]
    category_revenue[cat] = category_revenue.get(cat, 0) + o["amount"]

total = sum(category_revenue.values())

for category, revenue in category_revenue.items():
    share = revenue / total * 100
    print(f"{category:<12} {revenue:>7}  {share:.1f}%")
