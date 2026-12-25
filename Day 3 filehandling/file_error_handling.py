# Handle file-related errors

try:
    file = open("student_data.txt", "r")

    content = file.read()

    print("File Content:")
    print(content)

    file.close()

except FileNotFoundError:
    print("Error: File does not exist.")

except PermissionError:
    print("Error: Permission denied.")

finally:
    print("File handling operation completed.")