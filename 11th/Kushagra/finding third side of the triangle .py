#program for 
print("Do you want to find the third side of your right triangle?")
p=input("Yes or NO? :")
if p=="yes":
    print("lets go further. Please enter the following requirements")
if p=="no":
    print("You have to find it.")
a=int(input("Enter longest side of the triangle: "))
b=int(input("Enter another side of the triangle: "))
if a>b:
    c=((a**2)-(b**2))
    print("let me compute it...")
    print("Hey! it's ready")
    print("AND the third side is ",c)
else:
    print("Hey, the values are not correct")
c=q**2
a=int(input("Enter longest side of the triangle: "))
b=int(input("Enter another side of the triangle: "))
