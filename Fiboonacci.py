def fibo(n):
    if n<=0:
        return[]
    elif n==1 :
        return[0]
    fib=[0,1]
    for _ in range(2,n):
      fib.append(fib[-1] + fib[-2])
      return fib
n=int(input("Enter a number of fiboonacci series"))
print(fibo(n))