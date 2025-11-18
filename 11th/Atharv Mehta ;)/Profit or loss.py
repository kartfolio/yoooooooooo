cp=int(input("Enter total cast of products"))
sp=int(input("Enter total sales of products"))
if sp>cp:
    
    print("You Gained Profit!")
    print("Profit=",sp-cp)
    print("Profit Percentage = ",(sp-cp)/cp*100)
    print("Badhai Ho Aap Alakh Pandey Se Mil Sakte Ho")
else:
    print("You are in Loss!")
    print("Loss=",cp-sp)
    print("Loss Percentage=",(cp-sp)/cp*100)
    print("Tech Team Ko Bulao , Iska Youtube Insta Band Karwao")





