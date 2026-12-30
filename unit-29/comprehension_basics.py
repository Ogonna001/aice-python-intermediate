
numbers = [2, 4, 6, 8, 10, 12, 14, 16]

# Transform every number by squaring it
squared_numbers = [number ** 2 for number in numbers]

# Filter numbers greater than 8
filtered_numbers = [number for number in numbers if number > 8]

print("Original numbers:", numbers)
print("Squared numbers:", squared_numbers)
print("Numbers greater than 8:", filtered_numbers)

