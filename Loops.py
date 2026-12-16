for i in range(10):
  print(i,"\n")
  for i in range(2,10,2):
    print(i,"\n")
    fruits=["banana","mange","orange","graps"]
    for fruit in fruits:
      print(fruit.upper())
    for index,fruit in enumerate(fruits):
      print(index," ",fruit,"\n")

count=0
while count<5:
        print(count)
        count += 1
for n in range(10):
   if n==3:
    continue
   if n==7:
    break
print(n,"\n")

n==0
while n<3:
   print("looping\n",n)
   n +=1
else:
   print("Loop finished normally")