# Write a program to reverse a given integer using a while loop.

n = int(input("Enter positive integer: "))
reverse = 0
while n > 0:
    reverse = reverse * 10 + n % 10
    n //= 10
print("Reversed =", reverse)
