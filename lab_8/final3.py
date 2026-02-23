import sympy as sp

x, y = sp.symbols('x y')

f1 = x**2 * y + sp.cos(y)
f2 = x * y**2 + sp.sin(x)

F = sp.Matrix([f1, f2])
vars = sp.Matrix([x, y])

J = F.jacobian(vars)
det_J = J.det()

print("Jacobian Matrix:")
sp.pprint(J)

print("\nDeterminant of Jacobian:")
sp.pprint(det_J)
