print("Press 1 to LOGIN")
print("Press 2 to for SIGN UP")
p=int(input())
if p==1:
 while True:
  n=input("Enter Your Username")
  if n=="Siddhant":
      m=int(input("Enter the Password"))
      if m==14062009:
          print("Welcome Siddhant")
          break
      else:
         print("Password is Incorrect Try Again")
  else:
      print("Username is incorrect Try Again")
if p==2:
    user=input("Enter Your Username")
    pas=int(input("Enter Your Password"))
    cfrm=int(input("Please Confirm Your Password"))
    if cfrm==pas:
        print("Registered Successfully")
    else:
        print("Re-enter the Password")
        
            
