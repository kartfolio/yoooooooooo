print("Hello!")

def input_condition():
    l=[]

    print("Press")
    print("1. To add data in the list.")
    print("2. To delete an element in the list.")


    input_value=int(input("Enter: "))

    
    def add_data():
        data=input("Add the data: ")
        l.append(data)
        print("The list is updated!")
        print(l)
        more=input("Do you want to add more data? (y/n)")
        if more == "y": 
            add_data()
        else:
            print("")


    if input_value == 1:
        data=input("Add the data: ")
        l.append(data)
        print("The list is updated!")
        print(l)
        more=input("Do you want to add more data? (y/n)")
        if more == "y": 
            # add_data()
            input_condition()
        else:
            print("")


    if input_value == 2:
        print("The current list is:",l)
        l=[]
        data=input("Add the data: ")
        l.append(data)
        print("The list is updated!")
        print(l)
        more=input("Do you want to add more data? (y/n)")
        if more == "y":
            input_condition()
        else:
            print("")    
    
input_condition()