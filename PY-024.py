#Check whether a number is divisible by 5 and 11.

num=int(input("Enter the number: "))

if num%55==0:
    print(f"{num} is divisible by 5 and 11.")
else:
    print(f"{num} is not divisible by 5 and 11.")