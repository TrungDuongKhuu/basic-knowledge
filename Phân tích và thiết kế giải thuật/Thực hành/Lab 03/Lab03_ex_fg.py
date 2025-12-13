import itertools
import numpy as np

#Ex f
def calculate_circuit_weight(graph, circuit):
    weight = 0
    n = len(circuit)
    for i in range(n):
        weight += graph[circuit[i]][circuit[(i + 1) % n]]
    return weight
# Time complexity: O(n)
# Space complexity: O(1)

def travelling_salesman(graph):
    num_vertices = len(graph)
    vertices = list(range(num_vertices))
    
    min_weight = float('inf')
    best_circuit = None
    
    for permutation in itertools.permutations(vertices):
        current_weight = calculate_circuit_weight(graph, permutation)

        if current_weight < min_weight:
            min_weight = current_weight
            best_circuit = permutation
    
    return best_circuit, min_weight
# Time complexity: O(n! * n)
# Space complexity: O(n)


#Ex g
def knapsack_brute_force(weights, values, capacity):
    n = len(weights)
    max_value = 0
    best_subset = None

    for subset in itertools.chain.from_iterable(itertools.combinations(range(n), r) for r in range(n + 1)):
        total_weight = sum(weights[i] for i in subset)
        total_value = sum(values[i] for i in subset)
        
        if total_weight <= capacity:
            if total_value > max_value:
                max_value = total_value
                best_subset = subset

    return best_subset, max_value
# Time complexity: O(n * n**2) 
# Space complexity: O(1)


#Ex f
graph = np.array([
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
])

print("Ex f:")
best_circuit, min_weight = travelling_salesman(graph)
print("Best circuit:", best_circuit)
print("Minimum weight:", min_weight)

#Ex g
weights = [2, 3, 4, 5]  
values = [3, 4, 5, 6]   
capacity = 5          

print("Ex g:")
best_subset, max_value = knapsack_brute_force(weights, values, capacity)
print("Best subset of items:", best_subset)
print("Maximum value:", max_value)


