Number=int(input("Enter the Number:"))
print("The Factors are:")
s=0
for i in range (1,Number+1):
    if Number%i==0:
        print(i)
        s+=i
print("The sum of factors is:",s)
if s==Number*2:
    print(Number,"is a perfect number.")

else:
    print(Number,"is not a perfect number.")
