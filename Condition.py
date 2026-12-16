number= int(input("Enter Any Number:"))
if number%2==0:
    print("Is Even->",number)
elif number%2!=0:
   print("Is old ->",number)
else:
     print("Is not Even Not Odd->",number)

marks= int (input("Enter Your Marks"))

if marks >= 90:
    grade="A"
    print(f"Grade: {grade}")
elif marks >= 75:
    grade="B"
    print(f"Grade: {grade}")
elif marks >= 60:
    grade="C"
    print(f"Grade: {grade}")
else:
    grade="F"
    print(f"Grade: {grade}")


age=int(input("Enter your age"))
has_id = True
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
     print("Id required")
else:
   print("Too young to enter")

temp=30
is_sunny=True
if temp >25 and is_sunny:
    print("Greater day for the beach!")
