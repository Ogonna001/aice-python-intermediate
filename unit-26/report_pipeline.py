# Read-Process-Write Report

# Step 1: Write sample data to the source file
with open("source_data.txt", "w") as file:
    file.write("  python programming  \n")
    file.write("  file handling  \n")
    file.write("  csv data processing  \n")
    file.write("  software engineering  \n")
    file.write("  devops learning  \n")

# Step 2: Read data from the source file
with open("source_data.txt", "r") as file:
    lines = file.readlines()

# Step 3: Process the data in memory
cleaned_lines = []

for line in lines:
    cleaned_line = line.strip().title()
    if cleaned_line:
        cleaned_lines.append(cleaned_line)

# Step 4: Write the formatted report to a new file
with open("formatted_report.txt", "w") as file:
    file.write("LEARNING REPORT\n")
    file.write("====================\n")

    for number, line in enumerate(cleaned_lines, start=1):
        file.write(f"{number}. {line}\n")

print("Report created successfully!")
print("Check formatted_report.txt for the results.")
