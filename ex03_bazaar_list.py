# Bazaar shopping list

products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]

total = 0
max_price = 0
max_product = ""

for i in range(len(products)):
    print(f"{products[i]} - {prices[i]}")
    total += prices[i]
    if prices[i] > max_price:
        max_price = prices[i]
        max_product = products[i]

print(f"Total: {total} so'm")
print(f"Most expensive: {max_product}")

cheap = []
for i in range(len(products)):
    if prices[i] < 20000:
        cheap.append(products[i])

print("Under 20000:", ", ".join(cheap))
