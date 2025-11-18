number = int(input("Enter the number: "))

if number > 99 and number < 1000:
    final = number // 10 
    if final % 10 == 0:
        print("Ohh it is a tech number!")
    else:
        print("It is not a tech number!")
else:
    print("Enter a three digit number!")