import numpy as np

prices_kzt = np.array([4500, 12000, 850, 30000])
prices_usd = np.round(prices_kzt / 500, 2)

print(prices_usd)
