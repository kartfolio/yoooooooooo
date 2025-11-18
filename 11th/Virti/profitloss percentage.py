a=int(input("Enter the cost price:"))
b=int(input("Enter the selling price:"))
q="yes"
while q=="yes":
    if b>a:
      p=b-a
      c=(p*100)/a
      print("The profit % is:",c)
    elif a==b:
      print("There is neither profit nor loss.")

    else:
      l=a-b
      d=(l*100)/a
      print("The loss % is:",d)
    q=input("If you want to use it again enter yes or no :") 
