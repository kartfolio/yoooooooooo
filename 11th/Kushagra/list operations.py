a=[1,3,4,2,6,5,7,0]
print(a)
for i in range(5):
    print("1 to add an element in list")
    print("2 to remove last elemt")
    print("3 to sort the list")
    b=int(input("Enter the number to perform an action"))
    if b==1:
        c=int(input("Enter the element you want to add:"))
        a.append(c)
        print(a)
    if b==2:
        c=int(input("Enter the element you want to remove from the list:"))
        a.remove(c)
        print(a)
    if b==3:
        a.sort()
        print(a)
  
  
