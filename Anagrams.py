str1=input("").lower()
str2=input("").lower()

if sorted(str1)==sorted(str2):
    print("Anagrams")
else:
    print("Not Anagrams")
def freq(txt):
    result={}
    for char in txt:
        result[char]=result.get(char,0)+1
        return result
str3="listen"
str4="silent"
if freq(str3)==freq(str4):
    print("Anagrams")
else:
    print("Not Anagrams")