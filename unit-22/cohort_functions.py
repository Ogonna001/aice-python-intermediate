def get_grade(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"


def get_remark(grade):
    if grade == "A":
        return "Excellent work!"
    elif grade == "B":
        return "Good job!"
    elif grade == "C":
        return "Keep improving!"
    else:
        return "More effort needed."


def print_result(student):
    name = student["name"]
    score = student["score"]

    grade = get_grade(score)
    remark = get_remark(grade)

    print(f"Student: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print("-" * 30)


students = [
    {"name": "Ogonna", "score": 85},
    {"name": "Ada", "score": 72},
    {"name": "Chika", "score": 58},
    {"name": "Emeka", "score": 45}
]


for student in students:
    print_result(student)
