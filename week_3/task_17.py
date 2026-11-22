import numpy as np

scores = np.array([45, 78, 92, 55, 61, 88, 39, 70])
result = np.where(scores >= 60, "өтті", "өтпеді")

print(result)
