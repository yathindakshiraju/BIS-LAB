# Program 3: Ant Colony Optimization for the Travelling Salesman Problem
import math
import random

random.seed(1)

# 1. Generate the cities and compute the distance matrix
n = 10
cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]
d = [[math.dist(cities[i], cities[j]) for j in range(n)] for i in range(n)]

# 2. Parameters
ants, iterations = 20, 100
alpha, beta, rho, Q = 1.0, 3.0, 0.5, 100.0
tau = [[1.0] * n for _ in range(n)]          # every pheromone value = 1

def tour_length(t):
    return sum(d[t[k]][t[(k + 1) % n]] for k in range(n))

best_tour, best_len = None, float("inf")

# 3. For each iteration
for it in range(1, iterations + 1):
    tours = []
    for _ in range(ants):
        start = random.randrange(n)          # (i) start at a random city
        tour, visited = [start], {start}
        while len(tour) < n:                 # (ii) visit all cities
            i = tour[-1]
            choices = [j for j in range(n) if j not in visited]
            weights = [(tau[i][j] ** alpha) * ((1 / d[i][j]) ** beta) for j in choices]
            j = random.choices(choices, weights=weights)[0]
            tour.append(j)
            visited.add(j)
        L = tour_length(tour)                # (iii) close tour, compute length
        tours.append((tour, L))
        if L < best_len:                     # (iv) save best tour
            best_tour, best_len = tour[:], L

    for i in range(n):                       # (v) evaporate pheromone
        for j in range(n):
            tau[i][j] *= (1 - rho)
    for tour, L in tours:                    # (vi) deposit pheromone Q/L
        for k in range(n):
            a, b = tour[k], tour[(k + 1) % n]
            tau[a][b] += Q / L
            tau[b][a] += Q / L
    if it % 20 == 0:
        print(f"Iteration {it:3d}: best length = {best_len:.4f}")

# (vii) Output best tour and length
print("Best tour:", best_tour + [best_tour[0]])
print("Best length:", round(best_len, 4))
