import csv

# Create records and write them to a CSV file
records = [
    {"name": "Ogonna", "course": "Python", "score": 85},
    {"name": "David", "course": "DevOps", "score": 90},
    {"name": "Grace", "course": "JavaScript", "score": 78},
    {"name": "John", "course": "Python", "score": 92}
]

with open("students.csv", "w", newline="") as file:
    fieldnames = ["name", "course", "score"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(records)

# Read the records from the CSV file
with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(f"Name: {row['name']}, Course: {row['course']}, Score: {row['score']}")
