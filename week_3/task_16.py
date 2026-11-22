import numpy as np

A = np.array([[3, 2], [1, -1]])
b = np.array([12, 1])

print(np.linalg.solve(A, b))
