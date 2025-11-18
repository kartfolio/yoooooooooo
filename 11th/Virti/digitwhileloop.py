a=int(input("Enter a number:"))
n=0
m=0
p=0
while a>0:
    s=a%10
    print(s)
    n+=s
    if s%2==0:
        m+=s
    else:
        p+=s
    a=a//10
print()
print("the sum of even digits is:",m)
print("The sum of all the digits of the entered number: ",n)
print("the sum of odd digits is:",p)
