#the number are divisible by  7
n= int (input ("please enter the numbr "))
s=0
print ("factors of",n, "are")
if i in range (1,n+1):
    if n%i==0:
        print (i)
        s=s+i
        print ("sum of factore of givin no.=",s)
if s==n*2:
    print(n,"givin number is perfect no.")
else:
        print (n,"givin number is not prefet no.")
