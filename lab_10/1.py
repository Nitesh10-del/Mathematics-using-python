import numpy as np
import matplotlib.pyplot as plt
from numpy import linalg

A = np.array([[4, 1],
            [5, -2]])

B = np.array([50, 30])

solution = linalg.solve(A, B)

x_int = solution[0]
y_int = solution[1]


x = np.linspace(0, 20, 100)

y1 = 50 - 4*x
y2 = (5*x - 30)/2

plt.plot(x, y1, label="4x + y = 50")
plt.plot(x, y2, label="5x - 2y = 30")

plt.scatter(x_int, y_int, color='red')
plt.text(x_int, y_int, f"({x_int},{y_int})")

plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Intersection of Lines")
plt.legend()
plt.grid()

plt.show()