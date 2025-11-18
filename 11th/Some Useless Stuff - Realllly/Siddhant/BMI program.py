name=input("Enter Your Name")
h=float(input("Enter Your Height(In Centimetres)"))
w=float(input("Enter Your Weight(In Kilograms)"))
age=int(input("Enter Your Age"))
h=h/100
bmi=w/(h**2)
if bmi<=18:
    print("You Are Underweight:( , Your Body Mass Index is" ,bmi)          
elif bmi>18 and bmi<=25:
    print("You Are Healthy :) , Your Body Mass Index is" ,bmi)
elif bmi>25 and bmi<=30:
    print("You are overweighted Consider a doctor D: , Your Body Mass Index is" ,bmi)
elif bmi>30:
    print("You are extremely obese, consider a doctor ,Your Body Mass Index is" ,bmi)
tip=int(input("Any tips for good health, yes or no"))
if tip=="yes":
    print("Sleep 8 hours")
    print("Do exercise")
    print("Eat Green Vegetables")
    print("Consider A Doctor For Further Tips :)")
else:
    print("Thankyou, Consider A Doctor")
    print("Take Care , Be Well")
    
