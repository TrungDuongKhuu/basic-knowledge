import math
import numpy as np

n = int(input())
m = int(input())

array_distinct = [1, 2, 3, 4, 5, 6, 7, 8, 9]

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

def Ex1(n):
  x = 0
  for i in range(2, n+1):
    x = x + (1/(1 - math.pow(i, i)))
  return x 

def Ex2(n, m):
  y = 0 
  for i in range (1, n+1):
    y = y + math.pow(-1, n+1)*(1/(1 + math.pow(m,n)))
  return y

def Ex3(n):
  z = 0
  for i in range(1, n+1):
    z = z + math.pow(i,3)
  return z

def Ex4(n):
  if n == 0:
    return 1
  x = 1
  for i in range(1, n+1):
    x = x * i
  return x

def Ex5(a):
  result = []
  for i in a: 
    if i not in result:
      result.append(i)
    else:
      print("All elements in an array are not distinct")
      return
  print("All elements in an array are distinct")
  return

def Ex6(a):
  max = a[0]
  for i in a:
    if max < i:
      max = i
  return max

def Ex7(a, b):
  if a.shape[1] != b.shape[0]:
    print("The number of rows and columns of matrix A is not equal to the number of rows and columns of matrix B.")
    return 
  matrix = np.zeros((len(a), len(b)))
  for i in range(len(a)):
    for j in range(len(b)):
      matrix[i][j] = 0
      for k in range(len(a)):
        matrix[i][j] = matrix[i][j] + a[i][k] * b[k][j]
  return matrix.astype(int)

def Ex8(a, n):
  matrix = np.zeros((len(a), len(a)))
  for i in range(len(a)):
    for j in range(len(a)):
      matrix[i][j] = a[i][j] * n
  return matrix.astype(int)

def Ex9(a, b):
  if len(a) != len(b):
    print("The two matrices are not equal.")
    return 
  matrix = np.zeros((len(a), len(b)))
  for i in range(len(a)):
    for j in range(len(a)):
      matrix[i][j] = a[i][j] - b[i][j]
  return matrix.astype(int)

def Ex10(a, b):
  if len(a) != len(b):
    print("The two matrices are not equal.")
    return 
  matrix = np.zeros((len(a), len(b)))
  for i in range(len(a)):
    for j in range(len(a)):
      matrix[i][j] = a[i][j] + b[i][j]
  return matrix.astype(int)

print("Ex 1:")
print(Ex1(n))

print("Ex 2:")
print(Ex2(n, m))

print("Ex 3:")
print(Ex3(n))

print("Ex 4:")
print(Ex4(n))

print("Ex 5:")
print(Ex5(array_distinct))

print("Ex 6:")
print(Ex6(array_distinct))

print("Ex 7:")
print(Ex7(matrix1, matrix2))

print("Ex 8:")
print(Ex8(matrix1, 2))

print("Ex 9:")
print(Ex9(matrix1, matrix2))

print("Ex 10:")
print(Ex10(matrix1, matrix2))