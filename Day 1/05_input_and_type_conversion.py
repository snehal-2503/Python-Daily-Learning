# Program 5: Input and type conversion
# Example input values are assigned so the program runs with the shown output.
num1_text = "12"
num2_text = "8"

num1 = int(num1_text)
num2 = int(num2_text)
total = num1 + num2

print("First input:", num1_text)
print("Second input:", num2_text)
print("Sum:", total)
print("Total type:", type(total).__name__)
