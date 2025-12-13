import math
#Ex 1
print("Ex 1: ")
def thieves(dayX):
  if dayX  == 0:
    return 0
  elif dayX + thieves(dayX - 1) > 40:
    return 40
  return dayX + thieves(dayX - 1)

print(thieves(9))

#Ex 2
print("Ex 2: ")
def richest(x):
  if len(x) == 1:
    return x[0]
  return richest(x[1:]) if x[0] < richest(x[1:]) else x[0]

x = [50, 51, 99, 100, 120]
print(richest(x))

#Ex 3
print("Ex 3: ")
def ways_to_choose(n, k):
  if k == 0 or k == n:
      return 1
  else:
    return math.factorial(n) // (math.factorial(k) * math.factorial(n-k))
    
def choose_crew(n):
  n = 50
  target_combinations = 1000
  closest_diff = float('inf')
  closest_k = 0

  for k in range(n+1):
      combinations = ways_to_choose(n, k)
      diff = abs(combinations - target_combinations)
      if diff < closest_diff:
          closest_diff = diff
          closest_k = k
  return closest_k

print(choose_crew(50))

#Ex 4
print("Ex 4: ")
def way_to_choose_P(n, k):
  if k == 0 or k == n:
    return 1
  else:
    return math.factorial(n) // math.factorial(n - k)

def choose_crew_4(n):
  n = 50
  target_permutations = 10000
  closest_diff = float('inf')
  closest_k = 0

  for k in range(n+1):
      permutations = way_to_choose_P(n, k)
      diff = abs(permutations - target_permutations)
      if diff < closest_diff:
          closest_diff = diff
          closest_k = k
  return closest_k

print(choose_crew_4(50))

#Ex 5
print("Ex 5: ")
def char_stories(n):
  if n == 1:
    return 1
  if n == 2:
    return 2
  return char_stories(n-1)*2

print(char_stories(4))

#Ex 6
print("Ex 6: ")
def fibonacci(n):
  if n < 2:
    return 1
  else:
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(4))

def tower_of_hanoi(A, B, C, n):
    if n == 1:
        disk = A[1].pop()
        C[1].append(disk)
        print(f"Move disk {disk} from {A[0]} to {C[0]}")
        print(f"A: {A}, B: {B}, C: {C}")
    else:
        tower_of_hanoi(A, C, B, n - 1)
        
        disk = A[1].pop()
        C[1].append(disk)
        print(f"Move disk {disk} from {A[0]} to {C[0]}")
        print(f"A: {A}, B: {B}, C: {C}")
        
        tower_of_hanoi(B, A, C, n - 1)

n = 5
A = ['A', list(range(1, n+1))]  
B = ['B', []]  
C = ['C', []]  

print("Initial state:")
print(f"A: {A}, B: {B}, C: {C}")

print("Starting moves:")
tower_of_hanoi(A, B, C, n)

print("Final state:")
print(f"A: {A}, B: {B}, C: {C}")
