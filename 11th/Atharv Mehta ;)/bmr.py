n=input("gentleman and woman please type your name")
h=int(input("gentleman and woman please type your heightin CM"))
w=int(input("gentleman and woman please type your weight"))
h=h/100
b=w/(h**2)
print(n,"your body mass ratio is :",b)
if (b<=8):
    print(n,"your body mass ratio is not good doctor ki salah lo ")
elif (b>18) and( b<=25):
    print(n,"your body mass ratio is  good keep it maintain ")
elif (b>18) and( b<=25):
    print(n,"your body mass ratio is  good keep it maintain ")
elif (b>25) and( b<=28):
    print(n,"your body mass ratio is not good make it under 25 ")
elif (b>28):
    print(n,'seriously your weight is literally overweight')




 
