# Bus card - pay for each trip until the money runs out

balance = 20000
fare = 3400
trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home", "home-chorsu", "chorsu-home"]

count = 0
for trip in trips:
    if balance < fare:
        print(f"Not enough money for {trip}! Balance is only {balance}, top up the card.")
        break
    balance -= fare
    count += 1
    print(f"{trip}: -{fare}, balance {balance}")

print(f"End of day. Trips: {count}, spent: {count * fare} so'm")
