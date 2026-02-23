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