import sympy as sp

x, y = sp.symbols('x y')

f = sp.sin(x*y) + x**2 * y**3

fx = sp.diff(f, x)
f_xx = sp.diff(fx, x)
f_xy = sp.diff(fx, y)

print("f_xx =")
sp.pprint(f_xx)

print("\nf_xy =")
sp.pprint(f_xy)
