# program for numbers while loop
print("##########WELCOME##########")
n=int(input("please enter the number "))
sum=0
while n !=0:
    temp= n%10
    print(temp*temp," " ,temp*temp*temp)
    sum=sum+temp
    n =n//10
print("the sum of digit of a number= ",sum)
