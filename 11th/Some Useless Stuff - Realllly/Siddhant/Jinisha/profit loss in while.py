y="yes"
while y == "yes":
    x=int(input("enter the cost price:"))
    y=int(input("enter the selling price:"))
    if y>x:
        n=y-x
        r=(n*100)/x
        print("the profit % is",r)
    elif x==y:
        print("there is neither profit nor loss")
    else:
        l=x-y
        d=(1*100)/x
        print(" the loss % is",d)
    y =input("enter yes or no to reperform:")
