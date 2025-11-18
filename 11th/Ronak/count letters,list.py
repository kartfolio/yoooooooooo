a=input("Enter a paragraph")
count=0
r=list(a)
for i in r:
    if i =='a' or i =='A':
        count+=1
print("the total word a or A  found in para",count)
