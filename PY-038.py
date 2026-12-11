#Count the number of digits in an integer.

orgnum=int(input("Enter the number: "))

num=abs(orgnum)

dig=1
while True:
    if num<10**dig:
        print(f"Digit of {orgnum} is {dig}")
        break
    dig+=1