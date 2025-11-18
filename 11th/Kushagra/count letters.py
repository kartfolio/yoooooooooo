a=input("Enter the sentence: ")
b=list(a)
count=0
for i in b:
    if i=="a" or i=="A" or i=="e" or i=="o" or i=="i" or i=="u" or i=="E" or i=="I" or i=="O" or i=="U":
        count+=1
print(count)
