n = int(input("Enter the number: "))
count = 0
for i in range(0,n,2):
      even = ((i)**2)*2
      odd = ((i+1)**3)*2
      print(even-odd)
      count += 1



