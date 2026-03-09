import numpy as np
import matplotlib.pyplot as plt

x1, y1 = 1, 2
x2, y2 = 4, 6

x3, y3 = 1, 5
x4, y4 = 5, 2

m1 = (y2 - y1) / (x2 - x1)
m2 = (y4 - y3) / (x4 - x3)

if (1 + m1 * m2) == 0:
    theta = 90
else:
    tan_theta = abs((m1- m2) / (1 + m1 * m2))
    theta = np.degrees(np.arctan(tan_theta))

print("Angle between the lines =", theta, "degrees")

plt.plot([x1, x2], [y1, y2], label="Line 1")
plt.plot([x3, x4], [y3, y4], label="Line 2")

plt.scatter([x1, x2, x3, x4], [y1, y2, y3, y4], color="red")

plt.text(x1, y1, "(1,2)")
plt.text(x2, y2, "(4,6)")
plt.text(x3, y3, "(1,5)")
plt.text(x4, y4, "(5,2)")

plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Angle Between Two Lines")
plt.legend()
plt.grid()

plt.show()