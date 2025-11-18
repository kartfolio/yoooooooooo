def factor():
    n=int(input("Please enter the number:"))
    print("Factors of ",n,"are")

    s=0
    for i in range (1,n+1):
        if n%i==0:
           s=s+1
           print (i)



def prime():
    n=int(input("Please enter the number:"))

    s=0
    for i in range (1,n+1):
        if n%i==0:
           s=s+1
        #    print (i)

    if s==2:
        print("It is prime.")
    else:
        print("No")

what = int(input("Press\n1. Factor\n2.Prime"))

if what == 1:
    factor()

if what == 2:
    prime()