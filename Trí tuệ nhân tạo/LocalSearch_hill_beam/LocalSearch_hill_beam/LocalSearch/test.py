from problem import Problem
from search import LocalSearchStrategy
import numpy as np
import matplotlib.pyplot as plt

problem = Problem('monalisa.jpg')
localSearch = LocalSearchStrategy()

# path = localSearch.random_restart_hill_climbing(problem, 5)
# path = localSearch.local_beam_search(problem, 5)
def schedule(t):
    return 1/ (t**2)
path = localSearch.simulated_annealing_search(problem, schedule)


print("Best Path:", path)
print("Best local max: z =", path[-1][-1])

problem.draw_path(path)
