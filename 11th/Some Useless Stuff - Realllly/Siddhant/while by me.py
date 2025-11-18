print("Welcome @Siddhant Raju")
n=int(input("Enter the number"))
sum=0
while n!=0:
    temp=n%10
    print(temp**2, " ", temp**3, " ", temp**4, " ", temp**5, " ", temp**6)
    sum= sum+temp
    n=n//10
print("Sum of a digit of a number = ",sum)
