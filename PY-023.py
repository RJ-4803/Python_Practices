#Check whether a character is a vowel or consonant.

letter=input("Enter the character: ")


if letter=="a" or letter=="e" or letter=="i" or letter=="o" or letter=="o" :
    print(f"{letter} is vowel")
else:
    print(f"{letter} is consonant")


#Efficient code
'''

if letter in "aeiou" :
    print(f"{letter} is vowel")
else:
    print(f"{letter} is consonant")

'''