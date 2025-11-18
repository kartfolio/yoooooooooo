
n = int(input("How many students? "))
total = 0

for i in range(n):
    total += float(input(f"Enter marks of student {i+1} : "))

print("Total marks is,", total)
avg = total/n

print("Avg. marks is,", avg)