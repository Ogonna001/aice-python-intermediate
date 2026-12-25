# Writing and reading a file

with open("my_notes.txt", "w") as file:
    file.write("My name is Ogonna.\n")
    file.write("I am learning Python programming.\n")
    file.write("I am currently studying file handling.\n")
    file.write("Python makes it possible to read and write files.\n")
    file.write("I am improving my programming skills every day.\n")

# Reading the file

with open("my_notes.txt", "r") as file:
    lines = file.readlines()

# Printing each line with a number

for number, line in enumerate(lines, start=1):
    print(f"{number}. {line.strip()}")
