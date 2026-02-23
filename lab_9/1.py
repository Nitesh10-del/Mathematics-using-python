import sympy as sp

x = sp.symbols('x')

f = x**3 + 3*x**2 + 5

f_derivative = sp.diff(f, x)

value_at_2 = f_derivative.subs(x, 2)

print("Derivative of the function:", f_derivative)
print("Value of derivative at x=2:", value_at_2)