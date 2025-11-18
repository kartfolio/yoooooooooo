def factor():
    a=int(input("Enter the number: "))
    l=[]
    for i in range (1,a+1):
        if a%i==0:
            l.append(i)
    print(l)
def prime():
    l=[]
    a=int(input("Enter the number: "))
    for i in range(1,a+1):
        if a%i==0:
            l.append(i)
    if len(l)==2:
        print("This is a prime number: ")
        print(l)
    else:
        print("This is not a prime number: ")
        print(l)

p=int(input("FOR FINDING 'FACTORS' ENTER 1, TO FIND PRIME NUMBER ENTER 2 :"))
if p==1:
    factor()
if p==2:
    prime()
else:
    print("Invalid input")
