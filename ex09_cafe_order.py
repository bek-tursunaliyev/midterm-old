# Cafe order

menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
order = {"osh": 2, "somsa": 4, "choy": 3, "pizza": 1}


def bill(menu, order):
    subtotal = 0
    for item in order:
        if item not in menu:
            print(f"Sorry, we don't have {item} today :(")
            continue
        qty = order[item]
        line = menu[item] * qty
        subtotal += line
        print(f"{item} x{qty} = {line}")

    service = subtotal // 10
    print(f"Subtotal: {subtotal}")
    print(f"Service 10%: {service}")
    print(f"TOTAL: {subtotal + service} so'm")


bill(menu, order)
