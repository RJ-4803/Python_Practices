#Check whether a number is positive, negative or zero.

num=int(input("Enter the number: "))

"""
#Loc=7
if num!=0 :
    if num>0 :
        print(f"{num} is positive")
    else:
        print(f"{num} is negative")
else:
    print(f"{num} is zero")
"""
#Loc=6
if num>0 :
    print(f"{num} is positive")
elif num<0:
    print(f"{num} is negative")
else:
    print(f"{num} is zero")