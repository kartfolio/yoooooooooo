n=input("Please enter your name")
a=int(input("Enter your annual salary"))
if a<=800000:
    print("Tax on income is 2%")
    print("Tax deducted is: ",((2/100)*a))
    print("So you salary is: ",a-((2/100)*a))
if a>800000 and a<=1200000:
    print("Tax on income is 3%")
    print("Tax deducted is: ",((3/100)*a))
    print("So you salary is: ",a-((3/100)*a))
if a>1200000:
    print("Tax on income is 5%")
    print("Tax deducted is: ",((5/100)*a))
    print("So you salary is: ",a-((5/100)*a))

