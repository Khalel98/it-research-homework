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

total_revenue = sum(o["amount"] for o in orders_dicts)
unique_customers = {o["customer"] for o in orders_dicts}

order_count = {}
for o in orders_dicts:
    order_count[o["customer"]] = order_count.get(o["customer"], 0) + 1

with open("summary.txt", "w", encoding="utf-8") as f:
    f.write(f"Тапсырыстар саны: {len(orders_dicts)}\n")
    f.write(f"Жалпы түсім: {total_revenue}\n")
    f.write(f"Орташа сома: {total_revenue / len(orders_dicts)}\n")
    f.write(f"Бірегей клиенттер саны: {len(unique_customers)}\n")
    f.write(f"Ең белсенді клиент: {max(order_count, key=order_count.get)}\n")

with open("summary.txt", encoding="utf-8") as f:
    print(f.read())
