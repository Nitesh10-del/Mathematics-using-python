X = []
Y = []

print("Enter 3*3 matrix:")
for i in range(3):
    X.append(list(map(float, input().split())))

print("Enter constants:")
for i in range(3):
    Y.append(float(input()))

D = (X[0][0] * (X[1][1]*X[2][2] - X[1][2]*X[2][1])
     - X[0][1] * (X[1][0]*X[2][2] - X[1][2]*X[2][0])
     + X[0][2] * (X[1][0]*X[2][1] - X[1][1]*X[2][0]))

if D == 0:
    print("Inverse does not exist")
else:
    inv = [[0]*3 for _ in range(3)]

    inv[0][0] = (X[1][1]*X[2][2] - X[1][2]*X[2][1]) / D
    inv[0][1] = (X[0][2]*X[2][1] - X[0][1]*X[2][2]) / D
    inv[0][2] = (X[0][1]*X[1][2] - X[0][2]*X[1][1]) / D

    inv[1][0] = (X[1][2]*X[2][0] - X[1][0]*X[2][2]) / D
    inv[1][1] = (X[0][0]*X[2][2] - X[0][2]*X[2][0]) / D
    inv[1][2] = (X[0][2]*X[1][0] - X[0][0]*X[1][2]) / D

    inv[2][0] = (X[1][0]*X[2][1] - X[1][1]*X[2][0]) / D
    inv[2][1] = (X[0][1]*X[2][0] - X[0][0]*X[2][1]) / D
    inv[2][2] = (X[0][0]*X[1][1] - X[0][1]*X[1][0]) / D

    result = [sum(inv[i][j] * Y[j] for j in range(3)) for i in range(3)]

    print("x =", result[0])
    print("y =", result[1])
    print("z =", result[2])
