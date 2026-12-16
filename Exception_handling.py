def divide(a,b):
    try:
        result = a/b
    except ZeroDivisionError:
        print("Error : cannot divide by Zero")
        return None
    except TypeError:
        print("both arguments must be numbers")
        return None
    else:
        print("Division Success")
        return result
    finally:
        print("Division attemptfinished\n")

print(divide(10,2))
print(divide(10,0))
print(divide(10,"a"))

#your own exception 
def set_age(age):
    if age<0:
        raise ValueError("Age cant be negative")
    return age
try:
    set_age(-5)
except ValueError as e:
    print(f"cought error: {e}")

try:
    set_age(5)
except ValueError as e:
    print(f"cought error: {e}")

#Custom exception class
class InsufficientFundsError(Exception):
    pass
def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(f"Cannot withdraw {amount}, balance is {balance}")
    return balance - amount
try:
    withdraw(100,150)
except InsufficientFundsError as e:
    print(e)

try:
    withdraw(150,100)
except InsufficientFundsError as e:
    print(e)