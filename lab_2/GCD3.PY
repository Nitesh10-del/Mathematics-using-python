#GCD OF THREE NUMBERS
def gcd(a,b):
    while(b!=0):
        a,b=b,a%b
    return a  
a=abs(int(input("enter the val_1:")))
b=abs(int(input("enter the value_2:")))
c=abs(int(input("enter the value_3:")))
d=gcd(a,b)
e=gcd(d,c)
print(f"GCD of {a},{b},{c}={e}")