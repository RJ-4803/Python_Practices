#Find the largest of three numbers.

num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))
num3=int(input("Enter the number3: "))


"""
if num1> num2 :
    if num1>num3 :
        print(f"{num1} is the large")
    else:
        print(f"{num3} is the large")
else:
    if num2>num3 :
        print(f"{num2} is the large")
    else:
        print(f"{num3} is the large")
"""

"""
if num1 >= num2 and num1 >= num3:
    print(f"{num1} is the largest")

elif num2 >= num1 and num2 >= num3:
    print(f"{num2} is the largest")

else:
    print(f"{num3} is the largest")

"""

min = num1

if num2<min:
    min=num2
elif num3<min:
    min=num3

print(min)
