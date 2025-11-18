#Hey it is a program to decide something... yess something.. maybe whatever you choose!!!!
#I am writing this on 27 june 2025 
#Welcome, its me!!!


import time

print("\nHey!! Welcome!")
time.sleep(1)
name = input("\nPlease enter your name: ")

print(f"\nHey! {name}, its me Kartikeya!!")
time.sleep(1)

gender = input("\nAre you a girl or a boy (f/m): ")
gender.lower()
time.sleep(1)


confused = input("\nOkay, are you confused? (y/n): ")
confused.lower()
time.sleep(1)
print("\nOkay I understand!")

#funtion to ask...
def ask():

      time.sleep(1) 
      decide = input("\nDo you want me to decide it for you? (y/n): ")
      
      if decide == "y":
          time.sleep(1)  
          trust = input("\nSo do you trust me? (y/n): ")

          if trust == "y":
             time.sleep(1)
             is_trust_real = input("\nOhh.. how can you trust mee!!?? (idk/what): ")
             if is_trust_real != "what":
                 time.sleep(1)
                 
                 print("\nOkay its fine I understand it.. yess really!")
                 time.sleep(1)

                 really_cant_decide = input("\nSo you really can't decide? (y/n): ")
                 if really_cant_decide == "y":
                     time.sleep(1)
                     
                     asked_potato = input("\nDid you asked a potato???? (y/n): ")
                     if asked_potato == "y":
                         time.sleep(1)
                         
                         not_able_to_solve = input("\nSo he can't solve it!! (y/n)")
                         if not_able_to_solve == "y":
                             time.sleep(1)
                             print("\nIts fine.. I'll do that for you!!")


                         else:
                             print("\nHmmm.....")
                             time.sleep(5)

                      
                     else:
                         print("\nPlease ask him and then come to me..")
                         time.sleep(1)
                         start_again = input("\nSo do you want to start this mess again!! (y/n): ")
                         if start_again == "y":
                             ask()
                         else:
                            asked_potato_again = input("\nSo you asked the potato?(y/n): ")

                            if asked_potato_again == "y":
                                time.sleep(1)
                                print("\nAhhh.. lemee decide..")
                                if gender == "f":
                                    like_him = input("\nSo do you like him? (y/n/who): ")
                                    if like_him !="y" and like_him !="n":
                                        print("\nOhh him! Donald Trump!!")
                                        time.sleep(1)
                                        print("\nOkay lets stick to the point.. you can't decide..!")
                                        real_mess()

                                    else:
                                        who()
                                        
                                else:
                                  boy = input("So you are a boy!! Right?")
                                  if boy != "y":
                                      print("\nAhh.. You serious??")
                                      time.sleep(1)
                                      print("\nOkay lets stick to the point.. you can't decide..!")
                                      real_mess()
                            else:
                                real_mess()

                               
      else:
          time.sleep(1)
          print("\nOkay.. never mind!!")
          ask_again()


#funtion to ask again...
def ask_again():
    sure = input("\nAre you sure? (y/n): ")
    if sure == "y":
       bye_bye = input("\nSo are we going to say bye byee!! (y/n): ")
       if bye_bye == "y":
           print("\nHehe!! lets start it again!!!")
           ask()
       else:
           ask()
    else:
        ask()

def who():
    person = input("\nWho are you talking about?? Enter their name: ").strip()
    print(f"\nOhh {person}!! Got it. Let's move on!")
    

def real_mess():
    time.sleep(1)
    why_not_decide = ("So why can't you decide? (idk/what): ")
    if why_not_decide != "idk":
        print("\nAhhh you just wasting my time.....")
        time.sleep(1)
        bye_bye = input("So are we going to say bye byee!! (y/n): ")
        if bye_bye == "y":
           print("Hehe!! lets start it again!!!")
           ask()
        

if confused == "y":
   ask()
elif confused == "n":
   ask_again()
else:
    ask_again()
   

