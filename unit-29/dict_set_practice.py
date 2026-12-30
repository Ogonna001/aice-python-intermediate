
# Two parallel lists
names = ["Ogonna", "Chidinma", "Adaobi", "Michael", "John"]
scores = [85, 90, 75, 85, 60]

# Use zip() and a dictionary comprehension
student_scores = {name: score for name, score in zip(names, scores)}

# List containing duplicate first letters
first_letters = ["O", "C", "A", "M", "J", "O", "C", "A"]

# Use a set comprehension to extract unique letters
unique_letters = {letter for letter in first_letters}

# Display the results
print("Student scores:", student_scores)
print("Original first letters:", first_letters)
print("Unique first letters:", unique_letters)

