nested=[[1,2],[3,4],[5,6]]
print("Nested list:",nested)
result=[]
for sublist in nested:
    for item in sublist:
        result.append(item)
print("Nested list in ]Single list ",result)