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
        solution=0
        print("solution exist")
        for i in range(m):
            if(a*i-b)%m==0:
                solution=solution+i
                break
        m1=int(m/d)
        list=[]
        for i in range(d):
            list.append((solution+(i*m1)))
        print(list)
            
    else:
        print("solution does not exist")
solve_congruence(a,b,m)