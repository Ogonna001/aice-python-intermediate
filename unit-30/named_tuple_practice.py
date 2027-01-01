# Import namedtuple from collections
from collections import namedtuple

# Define a named tuple with three fields
Student = namedtuple("Student", ["name", "age", "country"])

# Create two student records
student1 = Student("Ogonna", 25, "Nigeria")
student2 = Student("Ada", 23, "Ghana")

# Access fields by name
print("Accessing fields by name:")
print("Student 1 Name:", student1.name)
print("Student 1 Age:", student1.age)
print("Student 1 Country:", student1.country)

print("Student 2 Name:", student2.name)
print("Student 2 Age:", student2.age)
print("Student 2 Country:", student2.country)

# Access fields by index
print("\nAccessing fields by index:")
print("Student 1 Name:", student1[0])
print("Student 1 Age:", student1[1])
print("Student 1 Country:", student1[2])

print("Student 2 Name:", student2[0])
print("Student 2 Age:", student2[1])
print("Student 2 Country:", student2[2])
