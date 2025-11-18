i="yes"
while i=="yes":
    n1=int(input("Enter first number: "))
    n2=int(input("Enter second number: "))
    o=input("Enter the operator you want to execute: ")
    if o=="+":
        print("Sum of the digits is: ", n1+n2)
    if o=="-":
        print("Difference of the digits is: ", n1-n2)
    if o=="*":
        print("Product of the digits is: ", n1*n2)
    if o=="/":
        print("Qoutient of the digits is: ", n1/n2)
    i=input("Do you want to do operations again: ")
