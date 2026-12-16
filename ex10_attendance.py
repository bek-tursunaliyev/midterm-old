# Attendance journal (1 = came, 0 = missed)

attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1],
}

perfect = []
for name in attendance:
    days = attendance[name]
    percent = sum(days) * 100 // len(days)

    flag = ""
    if percent < 80:
        flag = "WARNING"
    print(f"{name}: {percent}% {flag}")

    if 0 not in days:
        perfect.append(name)

print("Perfect attendance:", ", ".join(perfect))
