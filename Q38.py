# Write a program to calculate the sum of digits of a given number.

n = abs(int(input("Enter integer: ")))
total = 0
while n > 0:
    total += n % 10
    n //= 10
print("Sum of digits =", total)
