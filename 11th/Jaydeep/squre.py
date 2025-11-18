n= int(input("enter the numbure"))
sum =0 
while n!=0:
    temp = n%10
    print(temp**2," ",temp**3)
    sum =sum+temp 
    n=n//10
print ("the sum of digit of a number =" ,sum)
          
