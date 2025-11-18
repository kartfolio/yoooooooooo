a=input("Enter a name")
b=int(input("Please enter a height in cm"))
c=float(input("Please enter a weightin Kg"))
b=(b/100)
BMR=(c/b**2)
print("body mass index is",BMR)
if BMR<18:
    print("you are underweight to consult doctor")
elif BMR>=18 and BMR<=25:
    print("you are healthy person ")
elif BMR>25 and BMR<=28:
    print(" you are overweight consult with doctor")
else: 
    print(" you are in dangerous sitution ")


