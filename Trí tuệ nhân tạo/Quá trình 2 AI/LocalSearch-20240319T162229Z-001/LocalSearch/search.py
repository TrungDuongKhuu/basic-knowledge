import random
import math
import numpy as np
from problem import Problem  # Assuming Problem class is defined in problem.py

class LocalSearchStrategy:
    def search(self, problem: Problem, x: int, y: int):
        return (None, None)

class SimulatedAnnealingSearch(LocalSearchStrategy):
    def schedule(self, t):
        return 1 / (t ** 2)
    
    def compute_cost(self, x, y):
        return math.sin(x) + math.cos(y)
    
    def acceptance_probability(self, old_cost, new_cost, temperature):
        if new_cost < old_cost:
            return 1.0
        return math.exp((old_cost - new_cost) / temperature)
    
    def simulated_annealing_search(self, problem: Problem, initial_x: int, initial_y: int):
        X = problem.X
        Y = problem.Y
        Z = problem.Z
        
        path = [(initial_x, initial_y, Z[initial_y, initial_x])]
        # path = [Z[initial_y, initial_x]]

        current_x = initial_x
        current_y = initial_y
        current_z = Z[current_y, current_x]
        
        temperature = 100.0
        cooling_rate = 0.01
        
        while temperature > 1:
            # đi nhỏ hơn 
            # delta_x = random.randint(-1, 1)
            # delta_y = random.randint(-1, 1)
            
            # đi xa hơn 
            delta_x = random.choice([-5, 0, 5])
            delta_y = random.choice([-5, 0, 5])
        
            new_x = max(0, min(problem.w - 1, current_x + delta_x))
            new_y = max(0, min(problem.h - 1, current_y + delta_y))
            
            new_z = Z[new_y, new_x]
            
            # Compute the cost difference
            old_cost = self.compute_cost(current_x, current_y)
            new_cost = self.compute_cost(new_x, new_y)
            cost_diff = new_cost - old_cost
            
            # Determine whether to accept the new point
            if cost_diff < 0 or random.random() < self.acceptance_probability(old_cost, new_cost, temperature):
                current_x = new_x
                current_y = new_y
                current_z = new_z
                path.append((current_x, current_y, current_z))
                # path.append((current_z))
            
            # Cool down the temperature
            temperature *=1  - cooling_rate

        
        return path

