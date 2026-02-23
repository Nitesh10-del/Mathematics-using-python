# diagonaly dominant
def gauss_seidel(a1, b1, c1, d1,
                a2, b2, c2, d2,
                a3, b3, c3, d3, n):

    x, y, z = 0.0, 0.0, 0.0

    for i in range(n):
        x = (d1 - b1*y - c1*z) / a1
        y = (d2 - a2*x - c2*z) / b2
        z = (d3 - a3*x - b3*y) / c3

    return x, y, z


print("Enter coefficients of equation 1 (a1 b1 c1 d1):")
a1, b1, c1, d1 = map(float, input().split())

print("Enter coefficients of equation 2 (a2 b2 c2 d2):")
a2, b2, c2, d2 = map(float, input().split())

print("Enter coefficients of equation 3 (a3 b3 c3 d3):")
a3, b3, c3, d3 = map(float, input().split())

n = int(input("Enter number of iterations: "))

x, y, z = gauss_seidel(
    a1, b1, c1, d1,
    a2, b2, c2, d2,
    a3, b3, c3, d3,
    n
)

print(f"x = {x:.4f}")
print(f"y = {y:.4f}")
print(f"z = {z:.4f}")
