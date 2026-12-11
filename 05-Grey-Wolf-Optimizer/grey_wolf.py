# Program 5: Grey Wolf Optimizer
# Minimise f(x) = sum(x_i^2)
import random

def f(x):
    return sum(xi ** 2 for xi in x)

n, dim, iters = 20, 2, 100
low, high = -10, 10
random.seed(1)

wolves = [[random.uniform(low, high) for _ in range(dim)] for _ in range(n)]

for t in range(iters):
    # a. Rank wolves by fitness; the best three are alpha, beta, delta
    wolves.sort(key=f)
    leaders = [w[:] for w in wolves[:3]]
    # b. a decreases linearly from 2 to 0
    a = 2 * (1 - t / iters)
    # c. Move every wolf toward the average of the positions guided by the leaders
    for i in range(n):
        new = []
        for d in range(dim):
            xs = []
            for L in leaders:
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * L[d] - wolves[i][d])
                xs.append(L[d] - A * D)
            new.append(max(low, min(high, sum(xs) / 3)))
        wolves[i] = new
    if (t + 1) % 20 == 0:
        print(f"Iteration {t + 1:3d}: alpha f = {f(min(wolves, key=f)):.3e}")

alpha = min(wolves, key=f)
print("Alpha (best):", [round(x, 8) for x in alpha])
print("Value:", f(alpha))
