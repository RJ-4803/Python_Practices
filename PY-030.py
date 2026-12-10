#Calculate discounts based on purchase amounts.


print("25% discounts above Rs. 7500 purchase")
print(" 50% discounts above Rs. 14000 purchase")

amount=int(input("Enter the amount: "))

if amount>=14000:
    print(f"Final amount {amount-amount*0.5}")
elif 14000>amount>=7500:
    print(f"Final amount {amount-amount*0.25}")
else:
    print(f"Final amount {amount}")