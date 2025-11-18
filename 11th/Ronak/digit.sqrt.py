import math
r=int(input("Enter  the number="))
n=0
while r>0:
    n=r%10
    print(n,math.sqrt(n))
    r=r//10
