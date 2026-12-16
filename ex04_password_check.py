# Password inspector - length, digit, uppercase

passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99", "samarqand2025"]

for p in passwords:
    has_digit = False
    has_upper = False
    for ch in p:
        if ch.isdigit():
            has_digit = True
        if ch.isupper():
            has_upper = True

    if len(p) < 8:
        print(f"{p} -> WEAK (shorter than 8)")
    elif not has_digit:
        print(f"{p} -> WEAK (no digit)")
    elif not has_upper:
        print(f"{p} -> WEAK (no uppercase letter)")
    else:
        print(f"{p} -> STRONG")
