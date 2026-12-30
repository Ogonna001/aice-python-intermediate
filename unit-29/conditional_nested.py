
# List of student scores
scores = [85, 45, 72, 30, 90, 55, 40, 68]

# Label each score as Pass or Fail
results = ["Pass" if score >= 50 else "Fail" for score in scores]

# Nested list containing numbers
nested_numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Flatten the nested list into one list
flattened_numbers = [number for sublist in nested_numbers for number in sublist]

# Display the results
print("Student scores:", scores)
print("Pass or Fail results:", results)
print("Nested list:", nested_numbers)
print("Flattened list:", flattened_numbers)

