def get_grade(score):
    if score < 0 or score > 100:
        return "Invalid score"

    if score >= 70:
        return "A"

    if score >= 60:
        return "B"

    if score >= 50:
        return "C"

    return "F"


print(get_grade(85))
print(get_grade(65))
print(get_grade(40))
