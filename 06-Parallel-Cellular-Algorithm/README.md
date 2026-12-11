# Program 6: Parallel Cellular Algorithm

Minimise f(x) = Σ xᵢ² on a 10×10 wrap-around grid of cells. All cells update together, each moving towards its best neighbour.

## Algorithm

![Algorithm](notebook_photo.jpeg)

## Run

```
python3 parallel_cellular.py
```

## Output

```
Iteration  20: best f = 1.003e-05
Iteration  40: best f = 3.425e-06
Iteration  60: best f = 3.425e-06
Iteration  80: best f = 3.425e-06
Iteration 100: best f = 3.425e-06
Best cell: [0.001151, 0.001449]
Best value: 3.425218824454613e-06
```

![Output](output_screenshot.png)
