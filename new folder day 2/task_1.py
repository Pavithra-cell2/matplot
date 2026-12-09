# List of student names
names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]

# Write names into names.txt file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

# Read names from names.txt file
with open("names.txt", "r") as file:
    lines = file.readlines()

# Print names with line numbers
for number, name in enumerate(lines, start=1):
    print(number, name.strip())


    import csv

# 1. Create students.csv with 5 students
students = [
    {"name": "Alice", "marks": 85},
    {"name": "Bob", "marks": 54},
    {"name": "Charlie", "marks": 72},
    {"name": "Diana", "marks": 60},
    {"name": "Ethan", "marks": 91},
]

# 1. Create students.csv with 5 students
students = [
    {"name": "Arun", "marks": 85},
    {"name": "Priya", "marks": 54},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 60},
    {"name": "Karthik", "marks": 91},
]

with open("students.csv", mode="w", newline="", encoding="utf-8") as file:
  writer = csv.DictWriter(file, fieldnames=["name", "marks"])
  writer.writeheader()
  writer.writerows(students)

# 2. Read students.csv using csv.DictReader and print marks > 60
with open("students.csv", mode="r", newline="", encoding="utf-8") as file:
  reader = csv.DictReader(file)
  for row in reader:
    if int(row["marks"]) > 60:
      print(f"{row['name']} - {row['marks']}")




import json

# 1. Same 5 students
students = [
    {"name": "Arun", "marks": 85},
    {"name": "Priya", "marks": 54},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 60},
    {"name": "Karthik", "marks": 91},
]

# 2. Save to students.json using json.dump(indent=2)
with open("students.json", mode="w", encoding="utf-8") as file:
  json.dump(students, file, indent=2)

# 3. Read back with json.load and print marks above 60
with open("students.json", mode="r", encoding="utf-8") as file:
  loaded_students = json.load(file)

for student in loaded_students:
  if student["marks"] > 60:
    print(f"{student['name']} - {student['marks']}")


import json

# 1. Same 5 students
students = [
    {"name": "Arun", "marks": 85},
    {"name": "Priya", "marks": 54},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 60},
    {"name": "Karthik", "marks": 91},
]

# 2. Save to students.json using json.dump(indent=2)
with open("students.json", mode="w", encoding="utf-8") as file:
  json.dump(students, file, indent=2)

# 3. Read back with json.load and print marks above 60
with open("students.json", mode="r", encoding="utf-8") as file:
  loaded_students = json.load(file)

for student in loaded_students:
  if student["marks"] > 60:
    print(f"{student['name']} - {student['marks']}")


filename = "students.csv"

try:
  with open(filename, mode="r", encoding="utf-8") as file:
    content = file.read()
    print(content)
except FileNotFoundError:
  print(f"Error: '{filename}' was not found.")

  













