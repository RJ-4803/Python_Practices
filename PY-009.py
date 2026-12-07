#Swap the values of two variables.

num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))

print(f"Before swap")
print(f"Number1 is {num1}")
print(f"Number2 is {num2}")

num2=num1+num2

num1=num2-num1
num2=num2-num1

print(f"After swap")
print(f"Number1 is {num1}")
print(f"Number2 is {num2}")
