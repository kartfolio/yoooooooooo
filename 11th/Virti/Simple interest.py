p=int(input("The principal of the simple interest is:"))
t=int(input("The time for which the simple interest is not payed:"))
if t<3 :
    r=2
else :
    r=3
i= (p*r*t)/100
print("the simple interest is:" ,i)


