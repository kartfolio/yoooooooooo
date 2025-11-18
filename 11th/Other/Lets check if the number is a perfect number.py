print("*****Welcome to Perfect number checker*****")
print()
n = int(input("Pelase enter the number :"))
s=0
print("factors of ",n,"are")
for i in range(1,n+1):
    if n%i==0:
        print(i)
        s=s+i
print("sum of factore of given no.=",s)
if s == n*2:
    print(n," is perfect no.")
else:
    print(n," is not perfect no.")

print("*****Thank you*****")
