n=input("Enter the name of the employee")
a= int(input("Enter The Salary Of The Employee"))

if a<800000:
    tax= a*2/100
    a=a-tax
    print("Salary is",a)
    print("Tax is",tax)
    print("Thankyou Visit Again")
if a>800000:
    tax= a*3/100
    a=a-tax
    print("Salary is",a)
    print("Tax is",tax)      
    print("Thankyou Visit Again")
if a>800000 and a<1200000:
    tax= a*5/100
    a=a-tax
    print("Salary is",a)
    print("Tax is",tax)
    print("Thankyou Visit Again")
