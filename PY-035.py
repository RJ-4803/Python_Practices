#Calculate the sum of numbers from 1 to N.

end=int(input("Enter the limit of sum: "))

i=1
sum=0
while i<=end:
    sum+=i
    i+=1
print(f"Sum of {end} is {sum}")