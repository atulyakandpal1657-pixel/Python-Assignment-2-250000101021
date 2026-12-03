# Write a program to find the greatest among three numbers.

a = float(input("First: "))
b = float(input("Second: "))
c = float(input("Third: "))
if a > b and a > c:
    print("Greatest =", a)
elif b > a and b > c:
    print("Greatest =", b)
else:
    print("Greatest =", c)
