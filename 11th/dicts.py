Student = {"Name":"Arijit Singh","Roll":100,"Class":"MBA","Branch":"HR"}
print(Student)
Student["address"]="Mumbai"
print(Student)
#print(Student.values())
#print(Student.items())
#print(Student.keys())
if "Roll" in Student.keys():
    print("Yes it is present")
else:
    print("not found")
