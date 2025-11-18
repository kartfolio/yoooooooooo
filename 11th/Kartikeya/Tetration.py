#So what is tetration.. well basically if you look multiplication is repetitive addition .. i, exponentiation is repetative multiplication.. in the same way.. tetration is repetative exponentiation.

base = int(input("Please enter the base: "))
height = int(input("Please enter the height: "))

power = (base)**(base**height)
index = base**height
    
print(f"The tetration of {base} to height {height} will be ({base}^{index}) = {power}")