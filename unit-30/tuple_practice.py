# Create a tuple representing a fixed student record
student = ("Ogonna", 25, "Nigeria", "DevOps Engineering")

# Unpack the tuple into separate variables
name, age, country, course = student

print("Student Record:")
print("Name:", name)
print("Age:", age)
print("Country:", country)
print("Course:", course)

# Demonstrate swapping two variables
a = "Python"
b = "DevOps"

print("\nBefore swapping:")
print("a =", a)
print("b =", b)

a, b = b, a

print("\nAfter swapping:")
print("a =", a)
print("b =", b)

# Check whether a value exists in the tuple
if "Nigeria" in student:
    print("\nNigeria exists in the student record.")
else:
    print("\nNigeria does not exist in the student record.")
