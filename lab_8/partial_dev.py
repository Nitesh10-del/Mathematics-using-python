import sympy as sp
x,y=sp.symbols('x,y')
f=x**2*y+sp.cos(x)+sp.sin(y)
f_x=sp.diff(f,x)
f_y=sp.diff(f,y)


def partial_derivatives (expr,vats):
    drivstives={}
    for var in vars:
        drivatives[f"expr_{var}"]=sp.diff(expr,var)
    return

partials=partial_derivatives(expr,[x,y,z])
print(partials.items())


