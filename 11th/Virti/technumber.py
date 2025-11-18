a=int(input("ENTER A NUMBER:"))
if a>99 and a<1000:
    a=a//10
    if a%10==0:
        print("The entered number is a tech number.")
    else:
        print("The entered number is not a tech number.")
else:
    print("The entered number is not of three digit.")
   
     

    
    
    
