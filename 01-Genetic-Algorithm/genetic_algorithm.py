# Program 1: Genetic Algorithm
# Minimise f(x, y) = x^2 + y^2  (optimum is 0 at (0, 0))
import random

def f(p):
    return p[0] ** 2 + p[1] ** 2

POP, GENS, MUT_RATE, LOW, HIGH = 20, 50, 0.1, -10, 10
random.seed(1)

# 1. Random initial population of (x, y) chromosomes
pop = [[random.uniform(LOW, HIGH) for _ in range(2)] for _ in range(POP)]

def select(pop):
    # Tournament selection: the fitter of two random individuals
    a, b = random.sample(pop, 2)
    return a if f(a) < f(b) else b

def crossover(p1, p2):
    # Arithmetic crossover
    alpha = random.random()
    return [alpha * p1[i] + (1 - alpha) * p2[i] for i in range(2)]

def mutate(c):
    for i in range(2):
        if random.random() < MUT_RATE:
            c[i] += random.gauss(0, 1)
            c[i] = max(LOW, min(HIGH, c[i]))
    return c

best = min(pop, key=f)[:]
for gen in range(1, GENS + 1):
    new_pop = [best[:]]                       # elitism: keep the best
    while len(new_pop) < POP:
        child = mutate(crossover(select(pop), select(pop)))
        new_pop.append(child)
    pop = new_pop
    cand = min(pop, key=f)
    if f(cand) < f(best):
        best = cand[:]
    if gen % 10 == 0:
        print(f"Generation {gen:2d}: best f = {f(best):.6f}")

print("Best solution (x, y):", [round(v, 6) for v in best])
print("Best value f(x, y):", round(f(best), 8))
