#program to calculate bonus,name, monthly salary
#present salry +bonus
#wd>300 b=25, wd>285 n=15 wd>250 b=10 and wd<250 b=2
name=input("Enter your name: ")
ms=int(input("Enter your monthly salary: "))
pd=int(input("Enter the number of days you were present last year: "))
if pd>300 and pd<365:
    ms=ms+(ms*1/4)
    print("You will get 25% bonus")
if pd>285 and pd<300:
    ms=ms+(ms*15/100)
    print("You will get 15% bonus")
if pd>250 and pd<285:
    ms=ms+(ms*1/10)
    print("You will get 10% bonus")
if pd<250:
    ms=ms+(ms*1/50)
    print("You will get 2% bonus")
