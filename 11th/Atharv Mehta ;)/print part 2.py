print("*****Welcome To Perfect Number Checker*****")
n=int(input("Please Enter The Number"))
s=0
print("factors of ",n,"are")
for i in range(1,n+1):
    if n%i==0:
        print(i)
        s=s+i
print("Sum of factors of Given Number=",s)        
if s == n*2:
    print(n,"Given Number Is A Perfect Number")
else:
    print(n,"Given Number Is Not Perfect Number")
print("******Dhanyawad Bhai******")
