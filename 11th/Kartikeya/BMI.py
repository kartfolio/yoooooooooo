name=input("Type your name: ")
height=int(input("Enter your height (cm): "))
weight=int(input("Enter your weight (kg):"))
height=height/100
BMI=weight/(height**2)
print(name,"Your body mass index is :",BMI)

if BMI > 18 and BMI < 25:
    print("You're BMI is good!")
elif BMI < 18:
    print("You are under weight!")
elif BMI > 25:
    print("You are over weight!")
 
tips = input("Do you want health adivce! (y/n): ")

if tips == "y" and BMI < 18:
    print("1. Eat more food. ")
    print("2. Get some more weight. ")

if tips == "y" and BMI > 25:
    print("1. Eat less food. ")
    print("2. Lose some weight. ")


if tips == "n":
    print("Hope you stay fit.")
    print("Thank you for using the progrm.")
