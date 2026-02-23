import sympy as sp

x = sp.Symbol('x')
expr = x**2 + 2*x + 1
print(sp.factor(expr))

limit_val=sp.limit(sp.sin(x)/x,x,0)
print(limit_val)

integral=sp.integrate(sp.sin(x))
print(integral)

integral1=sp.integrate(sp.atan(x))
print(integral1)

derivative=sp.diff(x**2+2*x,x)
print(derivative)

A=sp.Matrix([[sp.sin(x),3],[sp.sin(x),6]])
det_A=A.det()
print(det_A)
sp.pprint(A)

