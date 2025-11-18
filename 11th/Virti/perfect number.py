a=int(input("enter the number:"))
print("the factors are:")
s=0
for i in range (1,a+1):
    if a%i==0:
        print(i)
        s=s+i
print("the sum of factors is:",s)
if s==a*2:
    print(a,"is a perfect number.")

else:
    print(a,"is not a perfect number.")
