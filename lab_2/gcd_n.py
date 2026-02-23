def gcd(a,b):
    while(b!=0):
        a,b=b,a%b
    return a

n=int(input("enter the value:"))
number=[]
for i in range(n):
    num=int(input(f"enter the {i+1}:"))
    number.append(num)

result=number[0]
for i in range(len(number)):
    result=gcd(result,number[i])
print("gcd of n number:",result)
