# Write a program to check whether a character is a vowel or consonant.

ch = input("Enter a character: ")
ch = ch.lower()
if len(ch) != 1 or not ch.isalpha(): 
    print("Enter one alphabetic character.")
elif ch in "aeiou": 
    print("Vowel")
else: 
    print("Consonant")
