import numpy as np

def power_method(A, X0, n):
    X = X0.astype(float)
    for i in range(n):
        X = np.dot(A, X)
        X = X / np.linalg.norm(X)

    AX = np.dot(A, X)
    eigen_value = np.dot(AX, X) / np.dot(X, X)
    return eigen_value, X


rows = int(input("Enter number of rows of matrix: "))
cols = int(input("Enter number of columns of matrix: "))

A = []
print("Enter matrix elements row-wise:")
for i in range(rows):
    row = list(map(float, input().split()))
    A.append(row)

A = np.array(A)

print("Enter initial eigenvector:")
X0 = np.array(list(map(float, input().split())))

n = int(input("Enter number of iterations: "))

max_eigenvalue, max_eigenvector = power_method(A, X0, n)

print("\nMaximum Eigenvalue:")
print(max_eigenvalue)

print("\nCorresponding Eigenvector:")
print(max_eigenvector)