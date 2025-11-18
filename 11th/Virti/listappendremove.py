l=[1,2,3]
print("The existing list is:",l)
a=int(input("Enter 1 to add an elment to the list or 2 to remove an element :"))
if a==1:
    b=input("Enter the element which is to be added:")
    l.append(b)
    print(l)
if a==2:
    b=int(input("Enter the element which is to be removed:"))
    l.remove(b)
    print(l)
