# Program 3: Ant Colony Optimization for TSP

Find a short tour through 10 random cities. Ants pick the next city with probability ∝ τ^α·(1/d)^β; pheromone evaporates at rate ρ and each ant deposits Q/L.

## Algorithm

![Algorithm](notebook_photo.jpeg)

## Run

```
python3 aco_tsp.py
```

## Output

```
Iteration  20: best length = 344.7696
Iteration  40: best length = 344.7696
Iteration  60: best length = 344.7696
Iteration  80: best length = 344.7696
Iteration 100: best length = 344.7696
Best tour: [4, 6, 9, 1, 5, 3, 8, 0, 7, 2, 4]
Best length: 344.7696
```

![Output](output_screenshot.png)
