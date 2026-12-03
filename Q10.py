# Write a program to calculate the sum of the digits of a two-digit number.

number = abs(int(input("Enter a two-digit number: ")))
tens = number // 10
units = number % 10
print("Sum of digits =", tens + units)
