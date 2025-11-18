#salary of the employees
n=input("please enter employee full name=")
r=int(input("please enter the employee salary="))
if r<=800000:
    tax= r*2/100
    a=r-tax
    print("tax is",tax,"final salary=",a)
if r>800000 and r<1200000:
    tax= r*3/100
    a=r-tax
    print("tax is",tax,"final salary=",a)
if r>800000 and r>1200000:
    tax= r*3/100
    a=r-tax
    print("tax is",tax,"final salary",a)

    

    
