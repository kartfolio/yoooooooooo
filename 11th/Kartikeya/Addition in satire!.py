#Hey it is a program to add!!
#I am writing this on 27 june 2025 
#Welcome, its me!!!



import time 

def sarcastic_add(a, b):
    time.sleep(1)
    print(f"Wow, you needed me to calculate {a} + {b}? That's... impressive.")
    return a + b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))


result = sarcastic_add(a, b)
time.sleep(1)
print(f"Calculating.........")
time.sleep(3)
print(f"Okay fine, the answer is {result}. Happy now?")