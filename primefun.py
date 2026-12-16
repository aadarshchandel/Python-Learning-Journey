# n=int(input("Enter number to checked is prime"))
# def is_prime(n):
#     if n<2:
#      return Flase
#     for i in range(2,n):
#        if n%i==0:
#           return False

#     return True
# print(is_prime(n))

def is_prime(n):
    if n<2:
        return False

    for i in range(2,n):
        if n%i==0:
            return False
        return True
n=int(input("Enter a number to checked is prime:"))
print(is_prime(n))