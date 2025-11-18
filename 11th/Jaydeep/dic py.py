a={
    "student" : "rahul",
    "class ": 4,
    "roll no." : 43,
    "subject" : "art",
    }
print(a)
print (a.keys () )
print (a.values () )
for i in a.values():
    if i=="rahul":
         print( "yes")
    else :
         print( " no " )
a.update({"addres":"dewash"})
print (a)
