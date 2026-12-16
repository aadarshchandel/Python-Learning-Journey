#Generators function using yield keyword
def Countdown(start):
    while start > 0:
        yield start
        start -= 1
for num in Countdown(5):
    print("Generators function using yield keyword\n",num)

#Generators are memory efficient for large sequences
def infinite_evens():
    n = 0
    while True:
        yield n
        n += 2
gen = infinite_evens()
print("Generators are memory efficient for large sequences\n",next(gen), next(gen), next(gen)) #0,2,4 (calculated on demand

#Generator expression
squares_gen = (x ** 2 for x in range(1000000)) # dosen't build the list in memory
print("Generator expression\n",next(squares_gen),next(squares_gen))

