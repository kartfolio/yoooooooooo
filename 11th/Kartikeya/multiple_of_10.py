s=0
number=int(input("Number:"))
for i in range(0,number):
    if i % 10 == 0:
        print(i)
        s=s+1

print("Total number of multiple of 10 between the range you decided are:", s)