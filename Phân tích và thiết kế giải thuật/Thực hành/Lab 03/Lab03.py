import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull

def factorial(n):
  r = 1
  for i in range(1, n+1):
    r = r * i
  return r 
# Time complexity: O(n)
# Space complexity: O(1)

def calculator_distance(point_1, point_2):
  distance = (point_1[0] - point_2[0])**2 + (point_1[1] - point_2[1])**2
  return distance
# Time complexity: O(1)
# Space complexity: O(1)

def calculate_circuit_weight(graph, circuit):
    weight = 0
    n = len(circuit)
    for i in range(n):
        # Add the weight of the edge from circuit[i] to circuit[(i + 1) % n]
        weight += graph[circuit[i]][circuit[(i + 1) % n]]
    return weight


#Ex 1
def ex_a (a, n): 
  if n == 0:
    return 1
  return ex_a(a, n-1) * a
# Time complexity: O(n)
# Space complexity: O(n)

#Ex 2
def ex_b (k, n):
  C = factorial(n)/(factorial(k)*factorial(n-k))
  return C
# Time complexity: O(n)
# Space complexity: O(1)


def ex_c(a, b):
  if a.shape[1] != b.shape[0]:
    return print("The number of rows and columns of matrix A is not equal to the number of rows and columns of matrix B.")
  matrix = np.zeros((len(a), len(b)))
  for i in range(len(a)):
    for j in range(len(b)):
      matrix[i][j] = 0
      for k in range(len(a)):
        matrix[i][j] = matrix[i][j] + a[i][k] * b[k][j]
  return matrix.astype(int)
# Time complexity: O(m*n*p)
# Space complexity: O(m*p)

def ex_d(list_point):
  compare_list = []
  for i in range(len(list_point)):
    for j in range(i + 1, len(list_point)):
      distance = calculator_distance(list_point[i], list_point[j])
      compare_list.append((list_point[i], list_point[j], distance))
  min_element = min(compare_list, key=lambda x: x[2])
  return min_element
# Time complexity: O(n**2)
# Space complexity: O(n**2)

def ex_e(points):
    hull = ConvexHull(points)

    # Vẽ các điểm
    plt.plot(points[:, 0], points[:, 1], 'o')
    # Vẽ Convex Hull
    for simplex in hull.simplices:
        plt.plot(points[simplex, 0], points[simplex, 1], 'k-')

    plt.title('Convex Hull')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.show()
# Time complexity: O(n*log(n))
# Space complexity: O(n)

matrix1 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
matrix2 = np.array([
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
])
points = [
    (0, 2),   # Điểm A
    (1, 3),   # Điểm B
    (-1, 4),  # Điểm C
    (2, 5),   # Điểm D
    (0, 1),   # Điểm E
    (0, -1),  # Điểm F
    (3, 2),   # Điểm G
    (-2, 2),  # Điểm H
    (0, 0)    # Điểm I
]

convex_hull = np.random.rand(30, 2)


print("Ex a: \n",ex_a(2,3))
print("Ex b: \n",ex_b(2,6))
print("Ex c: \n", ex_c(matrix1, matrix2))
print("Ex d: \n", ex_d(points))
print("Ex e: \n")
ex_e(convex_hull)
