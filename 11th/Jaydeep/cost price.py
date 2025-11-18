for i in range(1,6):
    a= int (input("enter the cost price"))
    b= int (input("enter thre selling price "))
    if a>b:
        l=a-b
        print("loss=",l)
        print("loss percent=",l/a*100)
        else:
        l=b-a
        print("profit =",l)
        print("profit percent=",l/a*100)
