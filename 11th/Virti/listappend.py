l=[]
a=0
while a<10:
    b=input("Enter the element to be added in sequence:")
    a+=1
    l.append(b)
print("The list is:",l)
print("The elements in the list are:")
for i in l:
    print(i)
l.reverse()
print(l)
