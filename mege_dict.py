dict1={"name":"Bob","age":22}
dict2={"city":"Dewas","Course":"B.tech"}
res =dict1 | dict2
print(res)
result = { **dict1, **dict2}
print(result)