a=int(input("Enter a number:"))
s=0
p=0
for i in range(0,a+1):
    if i%2==0:
        s+=(i**2)
    else:
        p+=(i**3)
print(s-p)
        
        
    
        
