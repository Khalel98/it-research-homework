def load_orders(path):
    with open(path, encoding="utf-8") as f:
        file_lines = [line.strip() for line in f if line.strip()]

    columns = file_lines[0].split(";")
    result = []
    for line in file_lines[1:]:
        order = dict(zip(columns, line.split(";")))
        order["price"] = int(order["price"])
        order["quantity"] = int(order["quantity"])
        order["amount"] = order["price"] * order["quantity"]
        result.append(order)
    return result


def city_stats(orders):
    result = {}
    for o in orders:
        city = o["city"]
        if city not in result:
            result[city] = {"orders": 0, "revenue": 0, "customers": set()}
        result[city]["orders"] += 1
        result[city]["revenue"] += o["amount"]
        result[city]["customers"].add(o["customer"])
    return result


orders_dicts = load_orders("orders.txt")
stats = city_stats(orders_dicts)
for city, info in stats.items():
    print(f"{city:<10} {info['orders']:>2}  {info['revenue']:>7}  {sorted(info['customers'])}")
