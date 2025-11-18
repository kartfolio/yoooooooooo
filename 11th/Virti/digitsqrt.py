import math
a=int(input("Enter a number:"))
s=0
while a>0:
    s=a%10
    print(s,math.sqrt(s))
    a=a//10
