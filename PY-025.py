#Create a simple calculator using conditions.

num1=int(input("Enter the number 1: "))
num2=int(input("Enter the number 2: "))
conditon=input("Enter the arithmetic: ")

if conditon=="+":
    print(f"Answer is {num1+num2}")
elif conditon=="-":
    print(f"Answer is {num1-num2}")
elif conditon=="*":
    print(f"Answer is {num1*num2}")
else:
    print(f"Answer is {num1/num2}")
