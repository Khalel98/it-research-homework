import numpy as np

m = np.array([[4, 9, 2], [3, 5, 7], [8, 1, 6]])

print(m.sum(axis=1), m.sum(axis=0))
print(np.round(m.mean(axis=1), 2), np.round(m.mean(axis=0), 2))
print(m.max(axis=1), m.max(axis=0))
