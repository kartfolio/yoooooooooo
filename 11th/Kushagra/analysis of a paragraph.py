s=input("Enter the paragraph:")
c=0
v=0
n=0
w=0
d=0
a=0
for i in s:
    c+=1
    if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
        v+=1
    else:
        n+=1
    if i==" ":
        w+=1
    if i.isdigit():
        d+=1
    if i.isalpha():
        a+=1
print("Total number of charcters are:",c)
print("Total number of vowels are:",v)
print("Total number of consonant are:",n)
print("Total number of words are:",w+1)
print("Total number of space are:",w)
print("Total number of digits are: ",d)
print("Total number of alphabets are: ",a)
