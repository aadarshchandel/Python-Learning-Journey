def is_prime(n):
      if n<=1:
       print("Number is not prime")
       return False
      for i in range(2,int(n**0.5)+1):
          if n%i==0:
              print("Number is not prime")
              return False
          print("Number is  prime")
          return True 
n=float(input('Enter a number'))
print(is_prime(n))