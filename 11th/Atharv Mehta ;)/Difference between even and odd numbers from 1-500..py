#1 to 500 Even and Odd numbers and find their difference
s=s1=0
for i in range(1,500):
 if i%2==0:
    s=s+i
 else:   
    s1=s+i
print("Sum of even numbers is",s)
print("Sum of odd number is",s1)
print("Difference Between The Sum Of Odd and Even Numbers is",  s1-s)
    
