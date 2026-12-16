# Exam results - no max() or sum(), doing it by hand

scores = [78, 45, 92, 61, 38, 85, 70]
pass_mark = 60

passed = 0
failed = 0
highest = scores[0]
total = 0

for s in scores:
    if s >= pass_mark:
        passed += 1
    else:
        failed += 1
    if s > highest:
        highest = s
    total += s

print(f"Passed: {passed}, Failed: {failed}")
print(f"Highest score: {highest}")
print(f"Average: {round(total / len(scores), 1)}")
