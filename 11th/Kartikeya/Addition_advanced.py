n = int(input("How many numbers? "))
total = 0
for i in range(n):
   total += float(input(f"Enter number {i+1}: "))

print("Total sum is:", total)

