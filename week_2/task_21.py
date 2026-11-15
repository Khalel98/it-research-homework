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


loaded = load_orders("orders.txt")
print(len(loaded))
print(loaded == orders_dicts)
