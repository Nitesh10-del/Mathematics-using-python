import sympy as sp

x, y, z = sp.symbols('x y z')

expr = x**2 * y + y * z**3 + sp.log(x + z)

def partial_derivatives(expr, variables):
    derivatives = {}
    for var in variables:
        derivatives[f"∂f/∂{var}"] = sp.diff(expr, var)
    return derivatives

partials = partial_derivatives(expr, [x, y, z])

for key, value in partials.items():
    print(key, "=", value)
