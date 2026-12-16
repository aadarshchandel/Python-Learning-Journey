def memorize(func):
    cache={}
    def wrapper(n):
        if n in cache:
            print("Getting from cache:",n)
            return cache[n]
        result=func(n)
        cache[n]=result
    return wrapper
@memorize
def square(n):
    print("calculating:",n)
    return n*n
print(square(5))
print(square(5))
print(square(10))
print(square(10))