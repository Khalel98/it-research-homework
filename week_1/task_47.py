def process(balance, operation):
    kind, amount = operation
    if kind == "deposit":
        return balance + amount
    if kind == "withdraw":
        if amount > balance:
            print(f"Ескерту: қаражат жеткіліксіз ({amount} шешу мүмкін емес, баланс {balance})")
            return balance
        return balance - amount
    print(f"Ескерту: белгісіз операция {kind}")
    return balance


balance = 10000
operations = [("deposit", 5000), ("withdraw", 3000), ("withdraw", 15000), ("deposit", 2000), ("withdraw", 4000)]

for op in operations:
    balance = process(balance, op)

print(f"Соңғы баланс: {balance}")
