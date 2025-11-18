name=input("Please enter your name: ")
ht=int(input("Enter your height (in centimeter): "))
wg=float(input("Enter your weight (in kilograms)"))
age=int(input("Enter your age: "))
ht=ht/100
bmi=wg/(ht**2)
if bmi<=18:
    print("Your are underweight, consider a doctor.","Your Body Mass Index is:",bmi)
elif bmi>18 and bmi<=25:
    print("You are healthy.","Your Body Mass Index is:",bmi)
elif bmi>25 and bmi<=30:
    print("You are overweight.","Your Body Mass Index is:",bmi)
elif bmi>30:
    print("You are extremely obese, consider a doctor.","Your Body Mass Index is:",bmi)
tip=input("Do you want some tips for good health? yes or no: ")
if tip=="yes":
    print("Exercise daily")
    print("Get 8 hours of sleep everyday")
    print("Eat healthy food")
else:
    print("Thank You")

