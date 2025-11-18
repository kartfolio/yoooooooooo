n= float(input("Enter The Number"))
if n<1000 and n>99:
    n=n//10
    if n%10==0:
        print("Given Number Is A Tech Number")
    else:
        print(n,"is a Three Digit Number But not a Tech Number")
else:
     print("Given Number Is Not A Tech Number ")
     
     

    
