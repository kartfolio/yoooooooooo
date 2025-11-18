name = input("Enter the name of the emmployee: ")
salary = int(input("Enter the salary: "))

annual_present = int(input("Enter the days you were present out of 365: "))

if annual_present > 300 and annual_present < 365 :
   bonus = salary*0.20
   print("The bonous you got is (20%):", bonus)
   final_salary = salary + bonus
   print("Your salary with bonus is: ",salary)


if annual_present > 285 and annual_present < 300 :
   bonus = salary*0.15
   print("The bonous you got is (15%):", bonus)
   final_salary = salary + bonus
   print("Your salary with bonus is: ",salary)



if annual_present > 250 and annual_present < 200 :
   bonus = salary*0.10
   print("The bonous you got is (10%):", bonus)
   final_salary = salary + bonus
   print("Your salary with bonus is: ",salary)



if annual_present < 200 :
   bonus = salary*0.02
   print("The bonous you got is (2%):", bonus)
   final_salary = salary + bonus
   print("Your salary with bonus is: ",final_salary)



