def greet(name,greeting={"Hello"}):
    return f"{greeting},{name}!"
print(greet("Alice"))
print(greet("bob","Hii"))
print(greet(name="Charlie",greeting="Hey"))
print(greet(greeting="Welcome",name="Dena"))

def calculator(length,width):
    area=length*width
    return area
print("Area->",calculator(6,3))
def min_max(numbers):
    return min(numbers),max(numbers)
low,high = min_max([4,2,8,5,6])
print(low,high)
#args and Kwargs
def total(*args):
    print("*args received as tuple:",args)
    return sum(args)
print(total(1,2,3))
print(total(10,20,30,40))

def describe_persion(**Kwargs):
    print("Kwargs received as dict:", Kwargs)
    for key, value in Kwargs.items():
        print(f" {key}: {value}")
describe_persion(name="Alice",age=22,city="Indore")

def full_summary(title, *args,**Kwargs):
    print("Title:",title)    
    print("Extra positional:",args)    
    print("Extra Keyword:",Kwargs)

full_summary("Report",1,2,3, author="Bob",year=2022)
#unpackaging when calling a functions
def add3(a,b,c):
    return a + b + c
nums = [1,2,3]
print(add3(*nums)) #unpack list into positional args

info = {"a":10,"b":20,"c":30}
print(add3(**info)) #unpack dict into keyord args