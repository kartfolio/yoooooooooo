a=int(input("enter your marks in CS: "))
if a>70:
    print("invalid input")
if a<=70 and a>=60 :
    print("you scored 25 marks inpractical")
    print("total marks scored in CS: ",a+25)
if a<60 and a>=50 :
    print("you scored 20 marks inpractical")
    print("total marks scored in CS: ",a+20)
if a<50 and a>=40 :
    print("you scored 15 marks inpractical")
    print("total marks scored in CS: ",a+15)
if a<40 and a>=30 :
    print("you scored 10 marks inpractical")
    print("total marks scored in CS: ",a+10)
if a<30 and a>=21 :
    print("you scored 5 marks inpractical")
    print("total marks scored in CS: ",a+5)
if a<21 and a>=0:
    print("You failed in exam")
    print("total marks scored in CS: ",a)
if a<0 :
    print("You got negative marks!!")
