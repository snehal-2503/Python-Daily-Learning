import csv

# Write CSV file

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Name", "Roll No", "Department"])
    writer.writerow(["Snehal", 71, "AIML"])
    writer.writerow(["Rahul", 72, "Computer"])

# Read CSV file

with open("students.csv", "r") as file:

    reader = csv.reader(file)

    print("Student Records:")

    for row in reader:
        print(row)