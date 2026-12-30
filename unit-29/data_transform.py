
# Raw names with inconsistent capitalisation and whitespace
raw_names = [
    "  ogonna",
    "CHIDINMA  ",
    " adaobi ",
    "  JOHN DOE  ",
    "mICHAEL"
]

# Clean and format names using method chaining
cleaned_names = [name.strip().title() for name in raw_names]

# Convert temperatures from Celsius to Fahrenheit
celsius_values = [0, 10, 20, 30, 40]

fahrenheit_values = [(celsius * 9/5) + 32 for celsius in celsius_values]

# Display the results
print("Raw names:", raw_names)
print("Cleaned names:", cleaned_names)
print("Celsius temperatures:", celsius_values)
print("Fahrenheit temperatures:", fahrenheit_values)

