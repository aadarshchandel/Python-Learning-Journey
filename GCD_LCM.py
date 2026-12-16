def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def lcm(a,b):
    return abs(a*b)//gcd(a,b)
a=12
b=18
print("GCD:",gcd(a,b))
print("LCM:",lcm(a,b))
