#Calculate the multiplication table of a given number.

num=int(input("Enter the numer: "))

for i in range(1,13):
    print(f"{i}x{num}={i*num}")
