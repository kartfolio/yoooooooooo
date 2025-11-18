n=int(input("enter the number: "))
s=0
#print("factors of",n,"are")
for i in range (1,n+1):
    if n%i==0:
        print(i)
        s=s+i
#print("factors of",n,"are")
if s == n*2:
    print(n,"number is perfect")
else:
    print(n,"number is not perfect")
