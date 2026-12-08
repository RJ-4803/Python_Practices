#Calculate the total bill including tax.

amount = int(input("Enter the amount: "))

tax= amount*0.12

fbill=amount+tax

print(f"Your final bill: {fbill}")