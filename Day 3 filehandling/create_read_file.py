# Create and read a text file

file = open("student.txt", "w")

file.write("Name: Snehal Patil\n")
file.write("College: KIT College\n")
file.write("Department: CSE AIML\n")

file.close()

# Read file

file = open("student.txt", "r")

print("Student Details:")
print(file.read())

file.close()