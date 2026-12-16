# Weather week in Tashkent

temps = [-2, 1, 4, 3, -1, 0, 5]

warm_day = 0
cold_day = 0
below_zero = 0
above_zero = []

for i in range(len(temps)):
    if temps[i] > temps[warm_day]:
        warm_day = i
    if temps[i] < temps[cold_day]:
        cold_day = i
    if temps[i] < 0:
        below_zero += 1
    if temps[i] > 0:
        above_zero.append(temps[i])

# +1 because day 1 is index 0
print(f"Warmest: day {warm_day + 1} ({temps[warm_day]}°C), Coldest: day {cold_day + 1} ({temps[cold_day]}°C)")
print(f"Days below zero: {below_zero}")
print(f"Above zero: {above_zero}")
