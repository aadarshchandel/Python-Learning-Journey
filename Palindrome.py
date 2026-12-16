text=input("Enter a String:\t")
reverse=""
for char in text:
    reverse=char+reverse
if text == reverse:
    print("String is Palindrome:\t",text)
else:
    print("String is not Palindrome:\t",text)
