# Create two sets representing course enrolment
python_students = {"Ogonna", "Ada", "John", "Mary", "David"}
devops_students = {"Ogonna", "John", "Peter", "Grace", "Mary"}

# Calculate the union
print("Students enrolled in either course:")
print(python_students | devops_students)

# Calculate the intersection
print("\nStudents enrolled in both courses:")
print(python_students & devops_students)

# Calculate the difference
print("\nStudents enrolled in Python but not DevOps:")
print(python_students - devops_students)
