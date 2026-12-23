# Program 7: Find the largest of three numbers
a = 25
b = 42
c = 18

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("Largest number is:", largest)
