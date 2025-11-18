def pc():
    a=int(input("Enter the number:"))
    for i in range(0,a+1,1):
        if a%i==0:
            if i ==1 and i==a:
                print("Prime number")
            else:
                print("Composite number")
def factors():
    a=int(input("Enter the number:"))
    for i in range(1,a+1,1):
        if a%i==0:
            print(i)
s=int(input("Enter 1 to find the factors and 2 to find if it is prime/composite number:"))
if s==1:
      factors()
if s==2:
      pc()

