n=int(input("enter the number"))
s=0
for i in range(1,n+1):
 if i%10==0:
     print(i+0)
     s=s+1
print("total number is",s)
