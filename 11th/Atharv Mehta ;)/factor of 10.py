n=int(input("please enter the number"))
s=0
for i in range(1,n+1):
 if i%7==0:
     print(i)
     s=s+1
print("total number that can divisible by 10 is =",s)
