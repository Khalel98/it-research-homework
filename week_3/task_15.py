import numpy as np

A = np.array([[4, 7], [2, 6]])
det = round(np.linalg.det(A), 2)
A_inv = np.linalg.inv(A)

print(det)
print(A_inv)
print(np.allclose(A @ A_inv, np.eye(2)))
