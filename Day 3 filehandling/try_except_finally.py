# Exception handling

try:
    num1 = 20
    num2 = 0

    result = num1 / num2

    print("Division:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

finally:
    print("Program execution completed.")