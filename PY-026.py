#Check whether three sides can form a triangle.

side1=int(input("Enter the side1 length: "))
side2=int(input("Enter the side2 length: "))
side3=int(input("Enter the side3 length: "))

if side1+side2>side3 and side2+side3>side1 and side3+side1>side2:
    print("You can able to form triangle")
else:
    print("You can not able to form triangle")
