text="Hello, world"
print(text)
print(text.strip())
print(text.lower())
print(text.upper())
print(text.capitalize())
print(text.casefold())
print(text.replace("world","Python"))

sentence ="the quick brown fox"
print(sentence.find("brown"))
print(sentence.find("wrow"))
print( "fox" in sentence)
print( "for" in sentence)
print(sentence.startswith("the"))
print(sentence.endswith("fox"))

#searching
words =sentence.split()
print(words)
csv_line = "a,b,c,d"
print(csv_line.split(","))
joined ="-".join(words)
print(joined)
joined ="-".join(csv_line)
print(joined)
#slicing
s="Programming"
print(s[0:6])
print(s[-4:])
print(s[::-1])
# f-string and formatting
name,score = "Alice",94.4
print(f"{name} \nscored = {score:.1f}%")
print(f"{name:>10}") #right-align in 10 chars


greet="Namaste Ujjain"
print(greet)
print(greet.lower())
print(greet.upper())
print(greet.replace("Namaste","Mahakal"))
print(greet.strip())
print(greet.capitalize())

statement="This is Holly Place of MP"
print(statement)
print(statement.find("Holly"))
print(statement.split())
print(statement.startswith("This"))
print(statement.endswith("MP"))
print("Place in statement" )
word=statement
print(word.split("-"))
csa_file="a,b,c,d"
print(csa_file.split(","))
joined="-".join(csa_file)
print(joined)
joined="-".join(word)
print(joined)
joined="".join(word)
print(joined)
d="developer"
print(d)
print(d[0:7])
print(d[-2:])
print(d[::-1])
city,code="Indore",09.09
print(f"The City is {city} and Code is {code:.1f}%")
print(f"{city:>1}")