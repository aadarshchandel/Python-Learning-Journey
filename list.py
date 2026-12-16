
# numbers=[10,20,30,40]

# print(numbers[0])
# print(numbers[1])
# print(numbers[2])
# print(numbers[3])
# numbers.append(9)
# print("List append function:",numbers)
# numbers.insert(0,1)
# print("List.insert at index ",numbers)
# numbers.remove(1)
# print("List.remove remove the element ",numbers)
# numbers.sort()
# print("List.sort sort the tuple in a order by default in assending order \n",numbers)
# square=[x**2 for x in range(10)]
# print(square)
# #vList comprehension
# even=[x for x in range(20)  if x % 2 ==0]
# print(even,"\n")
# words = ["hello","world","python"]
# lengths=[len(w) for w in words]
# upper_words=[w.upper() for w in words]
# print(lengths,upper_words)
# lengths=[len(w) for w in words]
# lower_words=[w.lower() for w in words]
# print(lengths,lower_words)

# city=["Mumbai","Delhi","Jaipur","Haydrabad","Banglore"]
# print(city)
# print(city[0])
gadgets=["Laptop","Mobile","Monitor","Printer","Mouse","Keyboard"]
print(type(gadgets))
print(len(gadgets))
print(gadgets[1:4])
print(gadgets[2])
# slice[start:stop:step]
print(gadgets[4:6])
# print(gadgets[0:3:7])
gadgets.append(6,"Pendrive")
print(gadgets)