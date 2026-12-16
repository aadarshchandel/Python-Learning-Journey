numbers=[1,2,3,4,4,3,1,2]
result=[]
seen=set()
for num in numbers:
    if num not in seen:
        result.append(num)
        seen.add(num)
print(result)