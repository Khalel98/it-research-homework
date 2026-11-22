import numpy as np

rng = np.random.default_rng(42)
nums = rng.integers(1, 101, size=10)

print(nums)
print(nums.max(), nums.min())
