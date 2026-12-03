# Write a program to print all prime numbers within a given range.

start = int(input("Enter start: "))
end = int(input("Enter end: "))
for i in range(max(2, start), end+1):
    for j in range(2, int(i**0.5)+1):
        if i % j == 0: break
    else: print(i, end=" ")
print()
