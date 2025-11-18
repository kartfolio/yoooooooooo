a= int(input("Enter the number"))
t=a//10
i=a%10
if a>99 and a<1000:
    if i>0:
        if t%10==0:
            print("This is a tech number")
        else:
            print("This is not a tech number")

    else:
        print("This is not a tech number")
else:
    print("This not a three digit number.")
    print("Enter a three digit number.")
