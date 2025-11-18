p=input("Enter your name:")
a=int(input("Enter the salary in Rs.:"))
if a>=1200000:
    d=a*5/100
    e=a-d
    print("The percentage tax deducted is 5%.") 
    print("the annual salary after tax deduction is:",e)
if a>=800000 and a<1200000:
    n=a*2/100
    o=a-n
    print("The percentage tax deducted is 2%.") 
    print("the annual salary after tax deduction is:",o)
if a<800000:
    m=a*1/100
    q=a-m
    print("The percentage tax deducted is 1%.") 
    print("the annual salary after tax deduction is:",q)

