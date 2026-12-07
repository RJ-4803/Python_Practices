#Convert seconds into hours, minutes and seconds.

seconds=int(input("Enter the seconds:"))

sec=seconds%60
min=(seconds//60)%60
hrs=(seconds//60)//60

print(f"Hours: {hrs} Minutes: {min} Seconds {sec}")