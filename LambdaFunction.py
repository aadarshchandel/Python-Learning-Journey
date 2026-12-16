#Basic lambda vs a normal function 
square = lambda x:x**2
def square_fn(x):
    return x ** 2
print(square(5))
print(square_fn(5))

add = lambda a, b: a + b
print(add(3,4))

#common real use: as a 'key' for sorting
students = [("Alice",88),("BOB",95),("Charlie",74)]
by_score = sorted(students,key=lambda s:s[1], reverse=True)
print(by_score)

words = ["apple","banana","mango","papaya"]
by_length=sorted(words,key=lambda w: len(w))
print(by_length)