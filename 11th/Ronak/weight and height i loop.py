n=input("please enter your full name=")
r=float(input("please enter the height in cm="))
s=float(input("please enter the weight in km="))
t=int(input("please enter your age="))      
r= (r/100)
BMR= (s/r*r)
if BMR<18:
      print("you are underweight need to consult the doctor")
      tip = input("do you want some tips to gain weight then print yes=")
      if tip=="yes":
          print("-you should eat protein food and protein shake ")
          print("-go to gym do daily exercises")
      else:
          print("***************THANKYOU FOR USING THE PROGRAM***************")
elif BMR>18 and BMR<25:
      print("congratulations you are a healthy person")
elif BMR>25 and BMR<28:
      print("you are  overweight please follow your diet and exercise")
elif BMR>30:
      print("please consult to the doctor because you are really overweighted")
      tip= input("do you want more tips regarding these then print yes=")
      if tip=="yes":
          print("-you should eat protein things and protein shake ")
          print("-go to gym do daily exercises")
      else:
          print("***************THANKYOU FOR USING THE PROGRAM***************")
