a=input("Emter your name:")
b=int(input("Enter the salary in Rs :"))
if b>1200000:
    t= b*5/100
    b= b-t
    print("the tax deduction is 5% :")
    print(b)
if b<=1200000 and b>800000 :
    m=b*2/100
    b= b-m
    print("the tax deduction is 2% :")
    print(b)
if b<800000:
    n=b*4/100
    b= b-n
    print("the tax deduction is 4% :")
    print(b)
