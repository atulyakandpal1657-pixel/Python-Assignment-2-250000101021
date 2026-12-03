# Write a program to check whether a number is divisible by 5 and 11.

n = int(input("Enter number: "))
if n % 5 == 0 and n % 11 == 0:
    print("The number is divisible by both 5 and 11.")
else:
    print("The number is not divisible by both 5 and 11.")
