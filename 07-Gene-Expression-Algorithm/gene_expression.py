# Program 7: Gene Expression Algorithm (Gene Expression Programming)
# Symbolic regression: find an expression that fits y = x^2 + x + 1
import random

random.seed(3)

FUNCS = {'+': 2, '-': 2, '*': 2}          # function symbols and their arity
TERMS = ['x', '1']                         # terminal symbols
HEAD = 7
TAIL = HEAD * (2 - 1) + 1                  # t = h(n_max - 1) + 1
GENE_LEN = HEAD + TAIL
POP, GENS, MUT_RATE = 50, 100, 0.05
DATA = [(x, x * x + x + 1) for x in range(-5, 6)]

def random_gene():
    head = [random.choice(list(FUNCS) + TERMS) for _ in range(HEAD)]
    tail = [random.choice(TERMS) for _ in range(TAIL)]
    return head + tail

def express(gene):
    # Translate the linear gene (Karva notation) into an expression tree, level by level
    root = [gene[0], []]
    level, i = [root], 1
    while level:
        nxt = []
        for node in level:
            for _ in range(FUNCS.get(node[0], 0)):
                child = [gene[i], []]
                i += 1
                node[1].append(child)
                nxt.append(child)
        level = nxt
    return root

def evaluate(node, x):
    s, kids = node
    if s == 'x':
        return x
    if s == '1':
        return 1
    a, b = evaluate(kids[0], x), evaluate(kids[1], x)
    return a + b if s == '+' else a - b if s == '-' else a * b

def to_str(node):
    s, kids = node
    return s if not kids else f"({to_str(kids[0])} {s} {to_str(kids[1])})"

def fitness(gene):
    # Lower is better: sum of absolute errors over the data points
    tree = express(gene)
    return sum(abs(evaluate(tree, x) - y) for x, y in DATA)

def mutate(gene):
    g = gene[:]
    for k in range(GENE_LEN):
        if random.random() < MUT_RATE:
            g[k] = random.choice(list(FUNCS) + TERMS) if k < HEAD else random.choice(TERMS)
    return g

def crossover(a, b):
    p = random.randrange(1, GENE_LEN)
    return a[:p] + b[p:]

def select(pop):
    a, b = random.sample(pop, 2)
    return a if fitness(a) < fitness(b) else b

# 1. Initial population of random genes
pop = [random_gene() for _ in range(POP)]
best = min(pop, key=fitness)

for gen in range(1, GENS + 1):
    # 2. Express, evaluate, select, recombine and mutate
    new_pop = [best[:]]                     # elitism
    while len(new_pop) < POP:
        new_pop.append(mutate(crossover(select(pop), select(pop))))
    pop = new_pop
    cand = min(pop, key=fitness)
    if fitness(cand) < fitness(best):
        best = cand[:]
    if gen % 20 == 0 or fitness(best) == 0:
        print(f"Generation {gen:3d}: best error = {fitness(best)}")
    if fitness(best) == 0:
        break

print("Best gene:", ''.join(best))
print("Expression:", to_str(express(best)))
print("Error:", fitness(best))
