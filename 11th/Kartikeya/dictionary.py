dict = {
    "First Name" : "Kartikeya",
    "Last Name" : "Rankaushal",
    "Age" : 16
    }

print(dict)
print(dict.items())
print(dict.keys())
print(dict.values())



ask = input("Do you want to add more data? (y/n)")

if ask.lower() == "y":
    number_of_data = int(input("Enter the number of data you want to enter: "))

    for i in range(0,number_of_data):
       key = input(f"Enter key {i+1}: ")
       value = input(f"Enter value for '{key}': ")
       dict[key] = value

print(dict)
