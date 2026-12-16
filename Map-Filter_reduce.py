from functools import reduce
numbers = [1,2,3,4,5,6,7,8,9,10]
#map: transform every element
squared=list(map(lambda x:x**2,numbers))
print(squared)
#filter : keep elements matching a condition
evens = list(filter(lambda x: x%2 == 0, numbers))
print(evens)
#reduce : combine into a single value
total= reduce(lambda acc, x: acc + x, numbers)
print(total) # sum of numbers
product= reduce(lambda acc, x: acc * x, numbers)
print(product)
#changing map + filter
result=list(map(lambda x:x**2,filter(lambda x:x%2==0,numbers)))
print(result) #square of even no
#comprehension equivalent (often preeferred for readability)
result2=[x**2 for x in numbers if x%2==0]
print(result2)
