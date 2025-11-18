a=int(input("enter the first angle :"))
b=int(input("enter the second angle :"))
c=int(input("enter the third angle :"))
if a+b+c>180:
    print("invalid angles")
if a==90 or b==90 or c==90:
    if a+b+c==180:
        print("the triangle is a right angled triangle ")
    

if a>90 or b>90 or c>90:
    if a+b+c==180:
        print ("the triangle is an obtuse angled triangle")
if a==60 and b==60 and c==60:
    if a+b+c==180:
        print ("the triangle is an equilateral triangle ")
