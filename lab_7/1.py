import numpy as np

def power_method(A, X0, n):
    X = X0.astype(float)
    for i in range(n):
        X = np.dot(A, X)
        X = X / np.linalg.norm(X)
    AX = np.dot(A, X)
    eigen_value = np.dot(AX, X) / np.dot(X, X)
    return eigen_value, X

A = np.array([[2, -12], [1, -5]])
X0 = np.array([1, 1], dtype=float)
n = 50

max_eigenvalue, max_eigenvector = power_method(A, X0, n)
print(max_eigenvalue)
print(max_eigenvector)