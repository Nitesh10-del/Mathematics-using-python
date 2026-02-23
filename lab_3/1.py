# linear congruence equation ax=b(mod m)=>(a-b)%m=0=>then we can say a is congurent to b modulo m
# find gcd of a,m.
# then check b is divisible by gcd => solution exist =>(no of sol=no of gcd)
# x1={0,1,2,3......m-1} such that m divides ax1-b in range of m
# m1=m/d
# x,x+m1,x+2m1......x+(d-1)m1 in ranfe of d
# 
# 
a=int(input("enter the value of a: "))
b=int(input("enter the value of b: "))
m=int(input("enter the value of m: "))
def gcd(a,b):
    while(b!=0):
        a,b=b,a%b
    return a

def solve_congruence(a,b,m):
    d=gcd(a,m)
    if(d==1):
        print("unique solution exist")
    elif(b%d==0):
        solution=[]
        print("solution exist")
        for i in range(m):
            if(a*i-b)%m==0:
                solution.append(i)
        print("solution: ",solution)
    else:
        print("solution does not exist")
solve_congruence(a,b,m)