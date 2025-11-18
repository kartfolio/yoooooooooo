# program for numbers while loop
print("##########WELCOME##########")
a=int(input("please enter the number:"))
n=0
m=0
while a>1:
    r=a%10
    print(r)
    a=a//10
    if r%2:
        n+=r
    else:
        m+=r
print("the sum of odd digits is =:",n)
print("the sum of even digits is =:",m)

