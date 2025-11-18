a=int(input("Enter a number:"))
s=1
for i in range(1,a+1,1):
    if i%10==0:
        print(i,s)
        s+=1

print("the total number of multiples till",a,"is",s-1)
