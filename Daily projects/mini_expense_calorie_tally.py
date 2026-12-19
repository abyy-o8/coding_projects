items = []

while True:
    name = input("Item (or Enter to finish): ").strip()
    if not name:
        break
    amount = float(input("Amount: "))
    items.append((name, amount))

total = sum(amount for _, amount in items)
print(f"Items: {len(items)} | Total: {total:.2f}")
