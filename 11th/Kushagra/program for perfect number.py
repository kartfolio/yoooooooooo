#program for perfect number
n=int(input("Enter the number: "))
s=0
for i in range (1,n):
    if n%i==0:
        print(i)
        s+=i
if s==n:
    print("Number is a perfect number",s)
else:
    print("Number is not a perfect number",s)
