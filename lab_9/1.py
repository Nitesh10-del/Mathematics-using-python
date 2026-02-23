import sympy as sp

x = sp.symbols('x')

f = x**3 - 6*x**2 + 9*x + 1

f_prime = sp.diff(f, x)
print("First Derivative:", f_prime)

critical_points = sp.solve(f_prime, x)
print("Critical Points:", critical_points)

f_double_prime = sp.diff(f_prime, x)
print("Second Derivative:", f_double_prime)

for c in critical_points:
    value = f_double_prime.subs(x, c)
    
    if value > 0:
        print("f has minimum value at x =", c)
    elif value < 0:
        print("f has maximum value at x =", c)
    else:
        print("No conclusion at x =", c)