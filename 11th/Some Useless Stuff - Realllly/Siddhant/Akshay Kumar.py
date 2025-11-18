p= int(input("Enter the  base side of triangle"))
q= int(input("Enter the perpendicular side of traingle"))
r= int(input("Enter the Hypoteneuse side of triangle"))

if (r*r)==(p*p)+(q*q):
    print("Great,This is an right angle triangle")
if (r*r)!=(p*p)+(q*q):
    print("This is not an right angle triangle")
    print("Try Using Different Values") 
