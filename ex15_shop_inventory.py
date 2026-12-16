# Shop inventory manager

stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150},
}


def sell(name, qty):
    left = stock[name]["qty"]
    if qty > left:
        print(f"Cannot sell {qty} {name} - only {left} left")
        return
    stock[name]["qty"] -= qty
    print(f"Sold {qty} {name}")


def restock(name, qty):
    stock[name]["qty"] += qty
    print(f"Restocked {name} +{qty}")


def report():
    print("--- INVENTORY ---")
    total = 0
    for name in stock:
        price = stock[name]["price"]
        qty = stock[name]["qty"]
        value = price * qty
        total += value
        if qty == 0:
            print(f"{name}: OUT OF STOCK")
        else:
            print(f"{name}: {qty} pcs x {price} = {value}")
    print(f"Total value: {total} so'm")


sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()
