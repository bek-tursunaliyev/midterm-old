# Text analyzer

def analyze(text):
    words = text.lower().split()

    longest = ""
    counts = {}
    for w in words:
        if len(w) > len(longest):
            longest = w
        if w in counts:
            counts[w] += 1
        else:
            counts[w] = 1

    print(f"Words: {len(words)}")
    print(f"Longest word: {longest}")
    print(f"Counts: {counts}")


analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")
