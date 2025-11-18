i="yes"

while i=="yes":
    c=int(input("Enter the cost price: "))
    s=int(input("Enter the selling price: "))
    if c<s:
        p=s-c
        print("Your gained money: ",p)
        print("profit percentage: ",p/c*100,"%")
    else:
        l=c-s
        print("Your lost money: ",l)
        print("loss percentage: ",l/c*100,"%")
    if c==s:
        print("No profit and no loss")
    i=input("Do you want to calculate again, if yes type 'yes'")
