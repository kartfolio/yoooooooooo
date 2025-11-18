e=0
o=0
n=int(input("Enter the number"))
while n!=0:
    t=n%10
    print(t)
if n%2==0:
    e=e+t
    print("sum of even ",e)
else:
    o=o+t
    print("sum of odd",o)
    n=n//10

