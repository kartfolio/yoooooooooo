#Hey it is a program to do some operations!!
#I am writing this on 7 July 2025 

import time

def sarcastic_add(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} + {b}? That's... impressive.")
    return a + b

def sarcastic_sub(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} - {b}? That's... impressive.")
    return a - b

def sarcastic_multi(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} * {b}? That's... impressive.")
    return a * b

def sarcastic_div(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} / {b}? That's... impressive.")
    return a / b

def sarcastic_modules(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} % {b}? That's... impressive.")
    return a % b

def sarcastic_power(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} ** {b}? That's... impressive.")
    return a ** b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))


what_to_do = int(input("What operation do you want to perform!\n 1. ADD\n 2. Subtraction\n 3. Multiply\n 4. Division\n 5. Modulus\n 6. Square\nEnter the operation number:  "))

if what_to_do == 1:
    result = sarcastic_add(a, b)
    time.sleep(1)
    print(f"Calculating.........")
    time.sleep(3)
    print(f"Okay fine, the answer is {result}. Happy now?")

elif what_to_do == 2:
    result = sarcastic_sub(a, b)
    time.sleep(1)
    print(f"Calculating.........")
    time.sleep(3)
    print(f"Okay fine, the answer is {result}. Happy now?")

elif what_to_do == 3:
    result = sarcastic_multi(a, b)
    time.sleep(1)
    print(f"Calculating.........")
    time.sleep(3)
    print(f"Okay fine, the answer is {result}. Happy now?")

elif what_to_do == 4:
    result = sarcastic_div(a, b)
    time.sleep(1)
    print(f"Calculating.........")
    time.sleep(3)
    print(f"Okay fine, the answer is {result}. Happy now?")

elif what_to_do == 5:
    result = sarcastic_modules(a, b)
    time.sleep(1)
    print(f"Calculating.........")
    time.sleep(3)
    print(f"Okay fine, the answer is {result}. Happy now?")

elif what_to_do == 6:
    result = sarcastic_power(a, b)
    time.sleep(1)
    print(f"Calculating.........")
    time.sleep(3)
    print(f"Okay fine, the answer is {result}. Happy now?")
    
else:
    print("Please enter a valid number!")