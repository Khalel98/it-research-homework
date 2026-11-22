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


def simulate(grid, steps):
    population = [grid.sum()]
    for _ in range(steps):
        grid = next_generation(grid)
        population.append(grid.sum())
    return grid, np.array(population)


glider = np.zeros((6, 6), dtype=int)
glider[0, 1] = glider[1, 2] = glider[2, 0] = glider[2, 1] = glider[2, 2] = 1

final, population = simulate(glider, 4)

show(glider)
show(final)
print(final)
print(population)
