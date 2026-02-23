# parallel assignment
# sequential/seprate assignment
# division algorithm= (a=b*q+r) where 0<=r<b and b!=0 
# while(b!=0)
#   a,b=b,a%b
#   return a (gcd)
# while finding the gcd of any two number ther must be positive inputs i.e (a,b)=>+ve
# Euclid's algorithhmc 
# import math
def gcd(a,b):
    while(b!=0):
        a,b=b,a%b
    return a
a=abs(int(input("enter the val_1:")))
b=abs(int(input("enter the value_2:")))
d=gcd(a,b)
print(f"GCD of {a},{b}={d}")
