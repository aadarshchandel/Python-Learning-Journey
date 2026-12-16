n= int(input("Enter number:"))
orignal=n
digits=len(str(n))
total=0
while n>0:
    digit = n%10
    total+=digit**digits
    n//10
if total==orignal:
    print("Armstron number")
else:
 print("Not a Armstrong")
