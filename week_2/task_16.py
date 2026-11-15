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

catalog = {"Mouse", "Keyboard", "Headphones", "Laptop", "Python Book",
           "Novel", "Dictionary", "Notebook", "Pen", "Backpack"}

sold = {o["product"] for o in orders_dicts}
not_sold = catalog - sold

print("Сатылған тауарлар:", sorted(sold))
print("Сатылмаған тауарлар:", sorted(not_sold))
print("Барлығы каталогта бар ма:", sold.issubset(catalog))
