import numpy as np


def count_neighbors(grid):
    padded = np.pad(grid, 1)
    m, n = grid.shape
    result = np.zeros_like(grid)
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            result += padded[1 + dr:1 + dr + m, 1 + dc:1 + dc + n]
    return result


grid = np.array([[0, 1, 0],
                 [0, 1, 0],
                 [0, 1, 0]])

print(count_neighbors(grid))
