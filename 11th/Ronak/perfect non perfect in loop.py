# program for numbers while loop
print("##########WELCOME##########")
a=int(input("please enter the number:"))
n=1
while a>1:
    r=a%10
    print(r)
    a=a//10
if r%2:
    n+=r
    print("perfect number is =:",n)
else:
    
    print("non-perfect number is =:",n)
print()
