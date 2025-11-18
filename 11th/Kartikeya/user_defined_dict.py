user_dict = {}

n = int(input("How many items do you want to add? "))

for i in range(n):
    key = input(f"Enter key {i+1}: ")
    value = input(f"Enter value for '{key}': ")
    user_dict[key] = value

print("\nYour dictionary:")
print(user_dict)
