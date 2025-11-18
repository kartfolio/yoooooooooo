print("Hello!")

want_to = input("Do you want to perform mathematical operations? (y/n): ")

if want_to == "y":
   print("Ohh! great... lets do some mathematics!\n")
   print("What do you want the program to do?")
  
   condition = input("Enter the symbol of the operation (+  -  *  **  /  //): ")

   if condition == "+":
      n = int(input("How many numbers? "))
      total = 0
      for i in range(n):
          total += float(input(f"Enter number {i+1}: "))

   print("Total sum is:", total)
else:
    print("Okay, maybe next time!")





# number1 = int(input("Please enter the first number: "))
# number2 = int(input("Please enter the second number: "))

