import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start=time.time()
        result = func(*args, **kwargs)
        end=time.time()
        print("Timer decorator call",f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.2)
    return "done"

slow_function()

# Decorator with arguments (a "decorator factory")
def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
          for _ in range(times):
            func(*args,**kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
   print("Decorator with arguments (a decorator factory)",f"Hello,{name}!")
greet("Alice")

#A Simple logging decorator 
def log_calls(func):
   @wraps(func)
   def wrapper(*args,**kwargs):
      print(f"calling {func.__name__} with args={args},kwargs={kwargs}")
      return func(*args, **kwargs)
   return wrapper
@log_calls
def add(a,b):
   return a + b
print("A Simple logging decorator ",add(3,4))