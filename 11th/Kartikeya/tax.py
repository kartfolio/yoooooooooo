#Program for tax!!!!!
# 7 august 2025

name = input("Enter your name: ").strip().title()
print(f"Hello {name}")
salary = int(input("Please enter your anual salary: "))

if salary > 1200000:
    tax = (5/100)*salary
    final_salary = salary - tax
    print(f"The amount of tax: {tax}%")
    print(f"Hey, {name}. Your final anual salary after tax deduction is: {final_salary}")

    


elif salary > 800000 and salary < 1200000:
    tax = (3/100)*salary
    final_salary = salary - tax
    print(f"The amount of tax: {tax}%")
    print(f"Hey, {name}. Your final anual salary after tax deduction is: {final_salary}")



elif salary < 800000:
    tax = (1/100)*salary
    final_salary = salary - tax
    print(f"The amount of tax: {tax}%")
    print(f"Hey, {name}. Your final anual salary after tax deduction is: {final_salary}")

