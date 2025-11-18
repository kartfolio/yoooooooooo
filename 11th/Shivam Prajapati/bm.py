n=int(input("please enter your full name"))
h=int(input("enter your height in cm"))
k=int(input("enter your weight in kg"))
a=int(input("enter your age"))
h=h/100
BMI=k/h*h
if BMI>18 and BMI<25:
    print("you are perfect keep smilling")
if BMI<18:
    print("your weight is over please consult the doctor")
if BMI>25 and BMI<28:
    print("your weight is so over")