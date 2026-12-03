# Write a program to find the greatest among two numbers.

a, b = float(input("First: ")), float(input("Second: "))
if a > b: 
    print("Greatest =", a)
elif b > a: 
    print("Greatest =", b)
else: 
    print("Both are equal")
