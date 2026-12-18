
# Working with Multiple Return Values

def analyse(numbers):
    # Find the smallest number
    minimum = min(numbers)

    # Find the largest number
    maximum = max(numbers)

    # Calculate the average
    average = sum(numbers) / len(numbers)

    # Return all three values
    return minimum, maximum, average


# Create a list of numbers
scores = [45, 78, 90, 65, 82]

# Call the function and unpack the returned values
minimum, maximum, average = analyse(scores)

# Print each result clearly
print("Numbers:", scores)
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Average:", average)

