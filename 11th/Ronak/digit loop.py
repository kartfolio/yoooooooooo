# program for numbers while loop
print("##########WELCOME##########")
a=int(input("please enter the number:"))
n=1
while a>1:
    r=a%10
    print(r)
    a=a//10
n+=r
print(n)
