def safe_load(path):
    orders = []
    errors = []
    with open(path, encoding="utf-8") as f:
        file_lines = [line.strip() for line in f]

    columns = file_lines[0].split(";")
    for number, line in enumerate(file_lines[1:], start=2):
        if not line:
            continue
        order = dict(zip(columns, line.split(";")))
        try:
            order["price"] = int(order["price"])
            order["quantity"] = int(order["quantity"])
        except ValueError:
            errors.append((number, line))
            continue
        order["amount"] = order["price"] * order["quantity"]
        orders.append(order)
    return orders, errors


orders_all, errors = safe_load("orders.txt")
print("Дұрыс тапсырыстар:", len(orders_all))
print("Қате жолдар:", errors)
print("Жалпы түсім:", sum(o["amount"] for o in orders_all))
