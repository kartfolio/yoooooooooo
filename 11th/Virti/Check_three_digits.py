#Checking if the number is three digit or not.

a=int(input("enter a number:"))
if a<1000 and a>99:
    print("The given number have three digits.")
else:
    print("The given number doesn't have three digits.")
