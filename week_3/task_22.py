import numpy as np


def show(grid):
    for row in grid:
        print(" ".join("#" if cell else "." for cell in row))
    print()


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


def next_generation(grid):
    neighbors = count_neighbors(grid)
    alive = (neighbors == 3) | ((grid == 1) & (neighbors == 2))
    return np.where(alive, 1, 0)


grid = np.array([[0, 1, 0],
                 [0, 0, 1],
                 [1, 1, 1],
                 [0, 0, 0]])
print(next_generation(grid))

blinker = np.array([[0, 0, 0, 0, 0],
                    [0, 0, 1, 0, 0],
                    [0, 0, 1, 0, 0],
                    [0, 0, 1, 0, 0],
                    [0, 0, 0, 0, 0]])

step1 = next_generation(blinker)
step2 = next_generation(step1)

show(blinker)
show(step1)
show(step2)
print(np.array_equal(blinker, step2))
