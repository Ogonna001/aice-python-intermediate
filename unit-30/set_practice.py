# Create a set containing five items
programming_languages = {"Python", "Java", "JavaScript", "C++", "Ruby"}

print("Original set:")
print(programming_languages)

# Add a new item to the set
programming_languages.add("Go")

print("\nAfter adding Go:")
print(programming_languages)

# Remove an item from the set
programming_languages.remove("Ruby")

print("\nAfter removing Ruby:")
print(programming_languages)

# Test membership for a value that exists
print("\nIs Python in the set?")
print("Python" in programming_languages)

# Test membership for a value that does not exist
print("\nIs PHP in the set?")
print("PHP" in programming_languages)
