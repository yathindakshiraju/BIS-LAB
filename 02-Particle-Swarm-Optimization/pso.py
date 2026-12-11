# Program 2: Particle Swarm Optimization
# Minimise the sphere function f(x) = sum(x_i^2)
import random

def f(x):
    return sum(xi ** 2 for xi in x)

n_particles, dim, iters = 30, 2, 100
w, c1, c2 = 0.7, 1.5, 1.5
low, high = -10, 10
random.seed(1)

# Initialise positions randomly within bounds, velocities to 0
x = [[random.uniform(low, high) for _ in range(dim)] for _ in range(n_particles)]
v = [[0.0] * dim for _ in range(n_particles)]
pbest = [p[:] for p in x]
gbest = min(pbest, key=f)[:]

for t in range(1, iters + 1):
    for i in range(n_particles):
        for d in range(dim):
            r1, r2 = random.random(), random.random()
            v[i][d] = (w * v[i][d]
                       + c1 * r1 * (pbest[i][d] - x[i][d])
                       + c2 * r2 * (gbest[d] - x[i][d]))
            x[i][d] = max(low, min(high, x[i][d] + v[i][d]))
        if f(x[i]) < f(pbest[i]):            # update personal best
            pbest[i] = x[i][:]
    gbest = min(pbest, key=f)[:]              # update global best
    if t % 20 == 0:
        print(f"Iteration {t:3d}: gbest f = {f(gbest):.3e}")

print("gbest:", [round(g, 8) for g in gbest])
print("f(gbest):", f(gbest))
