a=int(input("Enter the number"))
s=0
for i in range (1,a+1):
    if i%10==0:
        s+=1

print("There are", s,"numbers till", a,"that are divisible by 10")
