a=input("Enter :")
#if a==a[::-1]:
    #print("Yes, it is a palindrome.")
#else:
    #print("No, it is not a palindrome.")
b=a.count('a')+a.count('A')
print("The number of times a is occuring:",b)
c=a.count('a')+a.count('A')+a.count('e')+a.count('E')+a.count('i')+a.count('I')+a.count('o')+a.count('O')+a.count('u')+a.count('U')
print("The number of vowels in a given sentence is:",c)
d=a.count(' ')+1
print("The number of characters" ,d)
print("Thenumber of spaces ",a.count(' '))
print("The number of alphabets :",a.isalpha())
print("The number of constants :",a.isdigit())



