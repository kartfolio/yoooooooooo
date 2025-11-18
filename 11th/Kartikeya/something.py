the_string=input("String: ")
space_count=0
for i in the_string:
    if " " in i:
        # print(i)   
        space_count=1+space_count
print("Number of space = ",space_count)

