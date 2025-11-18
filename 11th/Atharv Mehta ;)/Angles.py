n= int(input("Enter the angle"))
if n==90:
    print("This is an Right Angle")
if n<90 and n>0:
    print("This is an Acute Angle")
if n>90 and n<0:
    print("This is an Obtuse Angle")
if n==180:
    print("This is an Complementary Angle")
if n==360:
    print("This is an Supplementary Angle")
if n>360:
    print("Given Number Is Not An Angle,Sorry")
if n>0 or n<360:
    print("Given Input Is Wrong")
    
