#PERCENTAGE CALCLATION IN LOOP
y="yes"
while y=="yes":
    n=int(input("enter the cost price="))
    r=int(input("enter the sells price="))
    if n>r:
        l=r-n
        print("loss=",l)
        print("loss in percentage=",l/n*100)
    if n<r:
        l=r-n
        print("profit=",l)
        print("profit in percentage=",l/n*100)
    if n==r:
        l=r-n
        print("neither profit nor loss=",l)
        print("neither profit nor loss in % =",l/n*100)
    y=input("do you want to performe again=")

