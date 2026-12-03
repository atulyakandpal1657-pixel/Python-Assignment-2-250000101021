# Write a program to perform addition, subtraction, multiplication and division on two numbers.

a = float(input("First number: "))
b = float(input("Second number: "))
print("Addition:", a+b, "Subtraction:", a-b, "Multiplication:", a*b)
if (b != 0):  
    print("Division:", a/b)
else: 
    print("Division is undefined (zero divisor).")
