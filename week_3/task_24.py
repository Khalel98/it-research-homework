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


rng = np.random.default_rng(2026)
world = (rng.random((10, 10)) < 0.35).astype(int)

final, population = simulate(world, 10)

print(population)
print("Бастапқы популяция:", population[0])
print("10 ұрпақтан кейін:", population[-1])
print("Ең көп популяция болған ұрпақ:", population.argmax())

show(final)
