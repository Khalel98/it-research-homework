prices = {"notebook": 450, "pen": 120, "backpack": 8500, "ruler": 200}
total = 0
max_item = None
max_price = 0

for item, price in prices.items():
    total += price
    if max_item is None or price > max_price:
        max_item = item
        max_price = price

print(f"Жалпы құны: {total}")
print(f"Ең қымбат тауар: {max_item} - {max_price}")
