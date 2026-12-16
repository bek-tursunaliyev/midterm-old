# Vocabulary trainer

words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}

score = 0
for word in words:
    correct = words[word]
    given = answers[word]
    if given == correct:
        score += 1
        print(f"{word} -> {given} ✓")
    else:
        print(f"{word} -> {given} ✗ (correct: {correct})")

percent = score * 100 // len(words)
print(f"Score: {score}/{len(words)} ({percent}%)")
