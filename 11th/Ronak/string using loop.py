data=input("please enter about India =")
print("total character=",len(data))
a=e=ii=o=u=r=s=t=0
for i in data:
    if i =='a' or i =='A':
        a=a+1
    if i =='e' or i =='E':
        e=e+1
    if i =='ii' or i =='II':
        ii=ii+1
    if i =='o' or i =='O':
        o=o+1
    if i =='u' or i =='U':
        u=u+1
    if i =='r' or i =='R':
        r=r+1
    if i =='s' or i =='S':
        s=s+1
    if i =='t' or i =='T':
        t=t+1
print(a,e,ii,o,u,r,s,t)
