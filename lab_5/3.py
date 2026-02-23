import numpy as np

A = []
B = []

print("Enter coefficients of 3x3 matrix:")
for i in range(3):
    A.append(list(map(float, input().split())))

print("Enter constants:")
for i in range(3):
    B.append([float(input())])

A = np.array(A)
B = np.array(B)

AB = np.hstack((A, B))

rank_A = np.linalg.matrix_rank(A)
rank_AB = np.linalg.matrix_rank(AB)
n = A.shape[1]

print("Rank of A =", rank_A)
print("Rank of [A|B] =", rank_AB)

if rank_A == rank_AB == n:
    print("System is CONSISTENT with UNIQUE solution")
    sol = np.linalg.solve(A, B)
    print("Solution:")
    print("x =", sol[0][0])
    print("y =", sol[1][0])
    print("z =", sol[2][0])

elif rank_A == rank_AB < n:
    print("System is CONSISTENT with INFINITE solutions")

else:
    print("System is INCONSISTENT (No solution)")