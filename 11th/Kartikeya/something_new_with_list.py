list_data = int(input("Enter the number of data you want: "))
data=[]

for i in range(0,list_data):
    data.append(input("Enter the data: "))

print("\nThe list:")
print(data,"\n")

print("The elements of list:")
for i in data:
    print(i)

print("\nThe list in reverse:")
data.reverse()
print(data,"\n")
