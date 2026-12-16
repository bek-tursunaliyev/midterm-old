# Quiz game engine

questions = [
    {"q": "Capital of Uzbekistan?", "options": ["Samarkand", "Tashkent", "Bukhara"], "correct": 1},
    {"q": "10 - 2 * 3 = ?", "options": ["24", "4", "6"], "correct": 1},
    {"q": "Which river flows into the Aral Sea?", "options": ["Amu Darya", "Volga", "Nile"], "correct": 0},
    {"q": "How many regions (viloyat) does Uzbekistan have?", "options": ["10", "12", "14"], "correct": 1},
    {"q": "What does print() do in Python?", "options": ["Shows text", "Deletes a file", "Makes a list"], "correct": 0},
]

answers = [1, 0, 0, 1, 0]


def play(questions, answers):
    score = 0
    for i in range(len(questions)):
        q = questions[i]
        picked = q["options"][answers[i]]
        right = q["options"][q["correct"]]

        if answers[i] == q["correct"]:
            score += 1
            print(f"Q{i + 1}: {q['q']} -> {picked} ✓")
        else:
            print(f"Q{i + 1}: {q['q']} -> {picked} ✗ (correct: {right})")

    percent = score * 100 // len(questions)
    if percent == 100:
        verdict = "Champion!"
    elif percent >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{len(questions)} ({percent}%) - {verdict}")


play(questions, answers)
