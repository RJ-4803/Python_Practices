#Calculate electricity bills using different unit ranges.

print("Unit ranges and price per unit")
print("0-30= Rs.5")
print("31-60= Rs.9")
print("61-80= Rs.13")
print("81-120= Rs.18")
print("Above 120 = Rs.22")



unit=int(input("Enter the units: "))

if 0<=unit<=30:
    print(f"Your bill is: {unit*5}")
elif 31<=unit<=60:
    print(f"Your bill is: {unit*9+30*5}")
elif 61<=unit<=80:
    print(f"Your bill is: {unit*13+30*9+30*5}")
elif 81<=unit<=120:
    print(f"Your bill is: {unit*18+20*13+30*9+30*5}")
else:
    print(f"Your bill is: {unit*22+40*18+20*13+30*9+30*5}")

