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


def customer_stats(orders):
    result = {}
    for o in orders:
        name = o["customer"]
        if name not in result:
            result[name] = {"orders": 0, "total": 0, "average": 0, "cities": set()}
        result[name]["orders"] += 1
        result[name]["total"] += o["amount"]
        result[name]["cities"].add(o["city"])

    for name in result:
        result[name]["average"] = result[name]["total"] / result[name]["orders"]
    return result


orders_dicts = load_orders("orders.txt")
cstats = customer_stats(orders_dicts)

for name, info in cstats.items():
    if len(info["cities"]) > 1:
        print("Бірнеше қаладан тапсырыс берген:", name, sorted(info["cities"]))

top_customer = max(cstats, key=lambda name: cstats[name]["total"])
print("Ең көп жұмсаған клиент:", top_customer, cstats[top_customer]["total"])
