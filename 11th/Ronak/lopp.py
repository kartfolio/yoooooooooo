l=[1,2,3,4,5]
r=int(input("PLEASE ENTER 1 TO ADD AND 2 TO REMOVE AN ELEMENT="))
if r==1:
    n=int(input("ENTER THE NUMBER TO BE ADDED="))
    l.append(n)
    print(l)
if r==2:
    n=int(input("ENTER THE NUMBER TO BE REMOVED="))
    l.remove(n)
    print(l)
          
