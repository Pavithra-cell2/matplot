import os
import csv
import shutil
import timeit

# 1. Create folder structure
os.makedirs("project/data", exist_ok=True)
os.makedirs("project/notebooks", exist_ok=True)
os.makedirs("project/reports", exist_ok=True)

# 2. Create employees.csv
with open("project/data/employees.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "City", "Salary"])
    writer.writerow(["Sai", "Chennai", 25000])
    writer.writerow(["Ram", "Bangalore", 30000])
    writer.writerow(["Arun", "Chennai", 28000])

# 3. Search Chennai (grep -i concept)
with open("project/data/employees.csv") as f:
    for line in f:
        if "chennai" in line.lower():
            print(line.strip())

# 4. Copy, rename and remove files
with open("project/data/sample.txt", "w") as f:
    f.write("Python Data Engineering")

shutil.copy("project/data/sample.txt", "project/data/copy.txt")
os.rename("project/data/copy.txt", "project/data/newfile.txt")
os.remove("project/data/newfile.txt")

# 5. List comprehension and for loop
numbers = [1, 2, 3, 4, 5]

print("List:", [x * 2 for x in numbers])

for x in numbers:
    print(x * 2)

# 6. Compare execution time
print(timeit.timeit("[x*2 for x in range(100)]", number=1000))

# 7. Create notes
with open("project/reports/notes.txt", "w") as f:
    f.write("""1. Jupyter Notebook is useful for data analysis.
2. It executes code cell by cell.
3. Python files are used for complete programs.
4. Python files are easy to reuse.""")

print("Task 1 completed successfully!")
