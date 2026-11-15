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

electronics_buyers = set()
books_buyers = set()

for o in orders_dicts:
    if o["category"] == "Electronics":
        electronics_buyers.add(o["customer"])
    elif o["category"] == "Books":
        books_buyers.add(o["customer"])

print("Екеуінен де:", electronics_buyers & books_buyers)
print("Тек Electronics:", electronics_buyers - books_buyers)
print("Кем дегенде біреуінен:", electronics_buyers | books_buyers)
