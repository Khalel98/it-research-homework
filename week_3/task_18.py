import numpy as np

degrees = np.array([0, 30, 45, 60, 90])
radians = np.deg2rad(degrees)

print(np.round(np.sin(radians), 3))
print(np.round(np.cos(radians), 3))
