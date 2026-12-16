#with dict() function
data={
    ("name","alice"),
    ("age",22),
    ("city","Banglore")
}

result=dict(data)
print("with dict() function",result)
#without dict() function
res={}
for key, value in data:
    res[key]=value
print("without dict() function",res)