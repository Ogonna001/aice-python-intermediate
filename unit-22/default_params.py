def greet_student(name, course="Python"):
    return f"Hello, {name}! Welcome to {course}."

# Calling the function without overriding the default parameter
print(greet_student("Ogonna"))

# Calling the function with a different course
print(greet_student("Ada", "DevOps"))
