# Program 4: Cuckoo Search
# Minimise f(x) = sum(x_i^2)
import math
import random

def f(x):
    return sum(xi ** 2 for xi in x)

n, dim, pa, iters = 25, 2, 0.25, 200
low, high = -10, 10
random.seed(1)

def levy(beta=1.5):
    # Mantegna's algorithm for a Levy-flight step
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
             (math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))) ** (1 / beta)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / beta)

def clip(x):
    return [max(low, min(high, xi)) for xi in x]

nests = [[random.uniform(low, high) for _ in range(dim)] for _ in range(n)]
best = min(nests, key=f)[:]

for it in range(1, iters + 1):
    # a. New solution for each nest by Levy flight; keep it if better
    for k in range(n):
        x = nests[k]
        new = clip([x[d] + 0.1 * levy() * (x[d] - best[d]) + 0.01 * random.gauss(0, 1)
                    for d in range(dim)])
        if f(new) < f(x):
            nests[k] = new
    # b. Abandon the worst pa fraction of nests; replace with random positions
    nests.sort(key=f)
    for k in range(n - int(pa * n), n):
        nests[k] = [random.uniform(low, high) for _ in range(dim)]
    # c. Update the best nest
    cand = min(nests, key=f)
    if f(cand) < f(best):
        best = cand[:]
    if it % 40 == 0:
        print(f"Iteration {it:3d}: best f = {f(best):.3e}")

print("Best nest:", [round(b, 8) for b in best])
print("Best value:", f(best))
