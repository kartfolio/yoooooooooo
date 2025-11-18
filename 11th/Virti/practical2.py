a=int(input("Enter a number:"))
p=0
for i in range(1,a+1,1):
    if a%i==0:
        print(i)
        p+=i
print("the sum of all the factors:",p)
if p==2*a:
    print("It is a Perfect number")
else:
    print("It is not a perfect number")

    
