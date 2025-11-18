# linear search program
l = ["Kartikeya","Kushagra","Virti","Jaydeep"]
student = input("Enter the student name : ")
flag = 0
for i in l:
    if i ==student:
        flag=1
        print("student found : ",l.index(i))
if flag ==0:
    print("sorry item not found")
    
