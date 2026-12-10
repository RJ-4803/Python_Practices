#Calculate grades based on examination marks.

marks=int(input("Enter the marks: "))

if marks>=75:
    print("Your grade is A")
elif marks>=65:
    print("Your grade is B")
elif marks>=55:
    print("Your grade is C")
elif marks>=45:
    print("Your grade is S")
else:
    print("Your grade is F")