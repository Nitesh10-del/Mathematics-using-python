X = []
Y = []

print("Enter coeffi of 3*3 matrix:")
for i in range(3):
    X.append(list(map(float, input().split())))

print("Enter const:")
for i in range(3):
    Y.append(float(input()))

def det3(m):
    return (m[0][0] * (m[1][1]*m[2][2] - m[1][2]*m[2][1])
            - m[0][1] * (m[1][0]*m[2][2] - m[1][2]*m[2][0])
            + m[0][2] * (m[1][0]*m[2][1] - m[1][1]*m[2][0]))

D = det3(X)

if D == 0:
    print("No unique solution")
else:
    D1 = det3([[Y[0], X[0][1], X[0][2]],
            [Y[1], X[1][1], X[1][2]],
            [Y[2], X[2][1], X[2][2]]])

    D2 = det3([[X[0][0], Y[0], X[0][2]],
            [X[1][0], Y[1], X[1][2]],
            [X[2][0], Y[2], X[2][2]]])

    D3 = det3([[X[0][0], X[0][1], Y[0]],
            [X[1][0], X[1][1], Y[1]],
            [X[2][0], X[2][1], Y[2]]])

    print("x :", D1 / D)
    print("y :", D2 / D)
    print("z :", D3 / D)
