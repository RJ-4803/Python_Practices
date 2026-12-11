#Calculate the sum of digits.

num=int(input("Enter the num: "))

digit_sum=0

while True:
    digit_sum+=num%10
    if num//10==0:
        print(digit_sum)
        break
    num=num//10