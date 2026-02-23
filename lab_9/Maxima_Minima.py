import sympy as sp

x, y = sp.symbols('x y')

func_input = input("Enter function in terms of x and y: ")
f = sp.sympify(func_input)

fx = sp.diff(f, x)
fy = sp.diff(f, y)

critical_points = sp.solve([fx, fy], (x, y), dict=True)
print("\nCritical Points:", critical_points)

fxx = sp.diff(fx, x)
fyy = sp.diff(fy, y)
fxy = sp.diff(fx, y)

for point in critical_points:

    x_val = point[x]
    y_val = point[y]

    if not x_val.is_real or not y_val.is_real:
        continue

    D = fxx.subs({x: x_val, y: y_val}) * \
        fyy.subs({x: x_val, y: y_val}) - \
        (fxy.subs({x: x_val, y: y_val}))**2

    print("\nAt point:", (x_val, y_val))

    if D > 0:
        if fxx.subs({x: x_val, y: y_val}) > 0:
            print("Local Minimum")
        else:
            print("Local Maximum")
    elif D < 0:
        print("Saddle Point")
    else:
        print("Test Inconclusive")