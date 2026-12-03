# Write a program to check whether a number is even or odd using a bitwise operator.

n = int(input("Enter number: "))
if n & 1 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
