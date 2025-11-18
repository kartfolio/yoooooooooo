cp=int(input("give the total cost of products"))
sp=int(input("give the total sales of products"))
if (sp>cp):
    print ("you are in profit")
    print("profit =",sp-cp)
    print("profit percentage =",(sp-cp)/cp*100,"%")
    print("badhai ho tum pakke vyapari ho")
else :
    print ("you are in loss")
    print("loss = -",cp-sp)
    print("loss percentage = -",(cp-sp)/cp*100,"%")
    print("tumhara profit chhuth kese raha hai yaar")
    
 
