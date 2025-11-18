i = 0

print("What do you want the program to do?")
print("Enter 1, for table generation")
print("Enter 2, for sqaure the numbers")
print("Enter 3, for cube of the number")
print("Enter 4, for tetration of the number")

condition = int(input("Enter your desired number for the desired task: "))

if condition == 1:
    number = int(input("Please enter the number: "))
    digit = int(input("Please enter the limit: "))

    while i<=digit:
      print(f"{number} X {i} = {i*number}")
      i=1+i


elif condition == 2:
    digit = int(input("Please enter the limit: "))

    while i<=digit:
      print(f"{i}^2 = {i*i}")
      i=1+i

elif condition == 3:
    digit = int(input("Please enter the limit: "))

    while i<=digit:
      print(f"{i}^3 = {i*i*i}")
      i=1+i


elif condition == 4:
    base = int(input("Please enter the base: "))
    height = int(input("Please enter the height: "))

    power = (base)**(base**height)
    
    print(f"The tetration of {base} to height {height} = {power}")