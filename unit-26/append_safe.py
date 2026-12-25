import os

# Write the initial records to the file
with open("records.txt", "w") as file:
    file.write("Record 1: Ogonna\n")
    file.write("Record 2: Python Programming\n")
    file.write("Record 3: DevOps Learning\n")

# Append two additional records without deleting the original content
with open("records.txt", "a") as file:
    file.write("Record 4: File Handling\n")
    file.write("Record 5: Software Engineering\n")

# Check if the file exists before reading it
if os.path.exists("records.txt"):
    with open("records.txt", "r") as file:
        records = file.readlines()

    # Display all records
    for record in records:
        print(record.strip())
else:
    print("The file does not exist.")
