# Write a program to calculate the remainder without using the modulus operator.

a= 17
b= 5
if b == 0: print("Division by zero is not allowed.")
else: print("Remainder =", a - (a // b) * b)
