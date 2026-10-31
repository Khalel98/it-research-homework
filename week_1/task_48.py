def average(scores):
    return sum(scores) / len(scores)


def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"


def best_student(journal):
    best_name = None
    best_avg = 0
    for name, scores in journal.items():
        avg = average(scores)
        if best_name is None or avg > best_avg:
            best_name = name
            best_avg = avg
    return best_name


journal = {"Aigerim": [85, 92, 78], "Nurlan": [65, 70, 58], "Dana": [95, 98, 91], "Arman": [45, 52, 40]}

print(f"{'Аты':<10}{'Орташа':>8}  {'Баға'}")
print("-" * 24)
for name, scores in journal.items():
    avg = average(scores)
    print(f"{name:<10}{avg:>8.2f}  {get_grade(avg)}")

print(f"\nҮздік студент: {best_student(journal)}")
