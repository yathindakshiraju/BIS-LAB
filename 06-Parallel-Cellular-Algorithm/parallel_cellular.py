# Program 6: Parallel Cellular Algorithm
# Minimise f(x) = sum(x_i^2) using a grid of cells that update in parallel
import random

def f(x):
    return sum(xi ** 2 for xi in x)

ROWS, COLS, dim, iters = 10, 10, 2, 100
low, high = -10, 10
random.seed(1)

# 1. Initialise every cell of the grid with a random solution
grid = [[[random.uniform(low, high) for _ in range(dim)] for _ in range(COLS)] for _ in range(ROWS)]

def neighbours(r, c):
    # Von Neumann neighbourhood on a wrap-around (toroidal) grid
    return [grid[(r - 1) % ROWS][c], grid[(r + 1) % ROWS][c],
            grid[r][(c - 1) % COLS], grid[r][(c + 1) % COLS]]

best = min((cell for row in grid for cell in row), key=f)[:]

for it in range(1, iters + 1):
    new_grid = [[None] * COLS for _ in range(ROWS)]
    # 2. Every cell updates at the same time from the current grid (parallel / synchronous)
    for r in range(ROWS):
        for c in range(COLS):
            cell = grid[r][c]
            nb_best = min(neighbours(r, c), key=f)
            # move towards the best neighbour plus a small random perturbation
            cand = [max(low, min(high, cell[d] + random.random() * (nb_best[d] - cell[d])
                                 + random.gauss(0, 0.1)))
                    for d in range(dim)]
            new_grid[r][c] = cand if f(cand) < f(cell) else cell[:]
    grid = new_grid
    # 3. Track the best cell found so far
    cand = min((cell for row in grid for cell in row), key=f)
    if f(cand) < f(best):
        best = cand[:]
    if it % 20 == 0:
        print(f"Iteration {it:3d}: best f = {f(best):.3e}")

print("Best cell:", [round(b, 6) for b in best])
print("Best value:", f(best))
