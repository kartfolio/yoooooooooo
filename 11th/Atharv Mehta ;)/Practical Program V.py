#Perfect Number:
s=0
n=int(input("Enter The Number"))
for i in range(1,n+1):
  if n%i==0:
    print(i)
    s+=i
print(s)
