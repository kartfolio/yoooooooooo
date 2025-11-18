a=input("please enter the paragraph")
count =0 
p = list(a)
for i in p:
    if  i=='a' or  i =='A':
        count+=1
print (" the total leter a or A found in para ", count )        
