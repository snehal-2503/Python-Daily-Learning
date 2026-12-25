# Write data into file

file = open("data.txt", "w")

file.write("Python Programming\n")

file.close()

# Append data

file = open("data.txt", "a")

file.write("File Handling\n")
file.write("Exception Handling\n")

file.close()

# Read file

file = open("data.txt", "r")

print("File Contents:")
print(file.read())

file.close()