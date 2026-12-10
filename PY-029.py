#Check a username and password.

username=input("Enter the username: ")
password=input("Enter the password: ")

if username=="renu" and password=="rj":
    print("Login successful")
elif username!="renu" and password=="rj":
    print("Username is incorrect")
elif username=="renu" and password!="rj":
    print("Password is incorrect")
else: 
    print("Username and Password are incorrect")

"""
username = input("Enter the username: ")
password = input("Enter the password: ")

if username == "renu":
    if password == "rj":
        print("Username and Password are correct")
    else:
        print("Password is incorrect")
else:
    if password == "rj":
        print("Username is incorrect")
    else:
        print("Username and Password are incorrect")
"""
