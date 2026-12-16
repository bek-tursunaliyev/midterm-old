# Taxi fare calculator

def fare(km, minutes, is_night):
    price = 5000 + km * 2000 + minutes * 300
    if is_night:
        price = price * 1.5
    # round to nearest 100
    return int(price / 100 + 0.5) * 100


rides = [(7, 18, False), (12, 25, True), (3, 9, False)]

n = 1
for km, minutes, night in rides:
    time = "night" if night else "day"
    print(f"Ride {n}: {km} km, {minutes} min, {time} -> {fare(km, minutes, night)} so'm")
    n += 1
