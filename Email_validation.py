email=input("Enter email id:")
if "@" in email and "." in email.split("@")[-1]:
    print("Valid Email format")
else:
    print("Invalid Email format")