#Check whether a year is a leap year.

year=int(input("Enter the year: "))

if year%4==0:
    print(f"{year} is the leap year")
else:
    print(f"{year} is not the leap year")