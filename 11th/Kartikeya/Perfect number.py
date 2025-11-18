n = int(input("Pelase enter the number :"))
s=0
print("factors of ",n,"are")
for i in range(1,n+1):
    if n%i==0:
        print(i)
        s=s+i
if s == n*2:
    print("The sum is, ",s)
    print("The number entered: ", n)

    print("Given number is perfect no.")
else:
    print("The sum is, ",s)
    print("The number entered: ", n)
    print("Given number is not perfect no.")

