# Currency exchange desk

def convert(amount_usd, rate):
    return amount_usd * rate


def convert_back(amount_uzs, rate):
    return round(amount_uzs / rate, 2)


rate = 12650
customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]

for name, usd in customers:
    print(f"{name}: {usd} USD = {convert(usd, rate)} so'm")

# bonus
print(f"500000 so'm = {convert_back(500000, rate)} USD")
