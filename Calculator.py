def add(a,b):
    return a+b
def subract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return"Cannot divided by Zero"
    return a/b
a=float(input("Enter 1st number"))
b=float(input("Enter 2nd number"))
op=input("Enter  operator(+,-,*,/)")
if op=="+":
 print("addition:",add(a,b))
elif op=="-":
 print("subctraction:",subract(a,b))
elif op=="*":
   print("multiplaction:",multiply(a,b))
elif op=="/":
   print("Division:",divide(a,b))
else:
   print("Invalid operator:",op)

