import numpy as np

salaries = np.array([250, 280, 300, 310, 320, 350, 2000])

print(round(salaries.mean(), 1))
print(round(np.median(salaries), 1))
print(round(salaries.std(), 1))

# 2000 деген үлкен жалақы орташаны көтеріп жібереді, ал медианаға ол әсер етпейді
