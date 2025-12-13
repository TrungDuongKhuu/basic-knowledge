import math
#Ex 1
print("Ex 1a: valid")
print("Ex 1b: invalid")
print("Ex 1c: invalid")
print("Ex 1d: valid")

#Ex 2
def Ex2a():
  for x in range(0,101):
    if math.pow(x,2) == math.pow(15,2) + math.pow(16,2):
      print("the given statement is correct when x = ",x," then math.pow(",x,", 2 ) equal to math.pow( 15 , 2 ) + math.pow( 16 , 2)")
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex2b():
  for x in range(0,101):
    if math.pow(x,2) == math.pow(12,2) + math.pow(16,2):
      print("the given statement is correct when x = ",x," then math.pow(",x,", 2 ) equal to math.pow( 12 , 2 ) + math.pow( 16 , 2 )")
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex2c():
  for x in range(-50,51):
    if math.pow(x,2) >= 99*x:
      print("the given statement is correct when x = ",x," then math.pow(",x,", 2 ) greater than or equal to 99 *",x)
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex2d():
  for x in range(50,101):
    if x*(x+1)*(x+2)%6 != 0:
      print("the given statement is correct when x = ",x," then x*(x+1)*(x+2)%6 not-equal-to 0")
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex2e():
  for x in range(0,101):
    for y in range(0,101):
      if math.sqrt(x+y)== math.sqrt(x)+ math.sqrt(y):
        print("the given statement is correct when x = ",x,"and y = ",y," then sqrt(x+y) = sqrt(x) + sqrt(y)")
        return 
    print("the given statement is incorrect for all values x within the given domain.")
  return

print("Ex 2a:")
Ex2a()
print("Ex 2b:")
Ex2b()
print("Ex 2c:")
Ex2c()
print("Ex 2d:")
Ex2d()
print("Ex 2e:")
Ex2e()

#Ex 3
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i*i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
def Ex3a():
  print("statement: ∀x ∈ Z, 0 ≤ x ≤ 100, math.pow(x,3) >= x")
  print("--> negated statements: ∃x ∈ Z, 0 ≤ x ≤ 100, math.pow(x,3) < x")
  for x in range(0,101):
    if math.pow(x,3) < x:
      print("the negated statement is correct exist x = ",x,"that math.pow(x,3) < x")
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex3b():
  print("statement: ∀x ∈ Z, 0 ≤ x ≤ 100, and x is even, x ∗ 3 + 1 is a prime number")
  print("--> negated statements: ∃x ∈ Z, 0 ≤ x ≤ 100, and x is even, x ∗ 3 + 1 is not a prime number")
  for x in range(0,101):
    if x%2==0 and is_prime(x*3+1)==False:
      print("the negated statement is correct exist x =",x,"that x ∗ 3 + 1 is not a prime number")
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex3c():
  print("statement: ∀x ∈ Z, 1 ≤ x ≤ 100, and x is even, x ∗ 5 + 3 is a prime number")
  print("--> negated statements: ∃x ∈ Z, 1 ≤ x ≤ 100, and x is even, x ∗ 5 + 3 is not a prime number")
  for x in range(1,101):
    if x%2==0 and is_prime(x*5+3) == False:
      print("the negated statement is correct exist x = ",x,"that x ∗ 5 + 3 is not a prime number")
      return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex3d():
  print("statement: ∀c ∈ Z, 0 < c ≤ 100, c%4 = 0, ∃a, b ∈ Z+, math.pow(c,2) = math.pow(a,2) + math.pow(b,2)")
  print("--> negated statements: ∃c ∈ Z, 0 < c ≤ 100, c%4 = 0, ∀a, b ∈ Z+, math.pow(c,2) != math.pow(a,2) + math.pow(b,2)")
  for c in range(0,101):
    for a in range (0,101):
      for b in range (0,101):
        if c%4==0 and math.pow(c,2) != math.pow(a,2) + math.pow(b,2):
          print("the negated statement is correct exist c = ",c,"that ∀a, b ∈ Z+, math.pow(c,2) != math.pow(a,2) + math.pow(b,2)")
          return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex3e():
  print("statement: ∀c ∈ Z, 0 < c ≤ 100, c%5 = 0, ∃a, b ∈ Z+, math.pow(c,2) = math.pow(a,2) + math.pow(b,2)")
  print("--> negated statements: ∃c ∈ Z, 0 < c ≤ 100, c%5 = 0, ∀a, b ∈ Z+, math.pow(c,2) != math.pow(a,2) + math.pow(b,2)")
  for c in range(0,101):
    for a in range (0,101):
      for b in range (0,101):
        if c%5==0 and math.pow(c,2) != math.pow(a,2) + math.pow(b,2):
          print("the negated statement is correct exist c = ",c,"that ∀a, b ∈ Z+, math.pow(c,2) != math.pow(a,2) + math.pow(b,2)")
          return 
  print("the given statement is incorrect for all values x within the given domain.")
  return

def Ex3f():
  print("statement: ∃c ∈ Z, 0 < c ≤ 100, math.pow(c,2) ≤ c")
  print("--> negated statements: ∀c ∈ Z, 0 < c ≤ 100, math.pow(c,2) > c")
  for c in range(0,101):
    if math.pow(c,2) <= c:
      print("the negated statement is incorrect when c = ",c,"that math.pow(c,2) <= c")
      return 
  print("the given statement is correct for all values x within the given domain.")
  return

print("Ex 3a:")
Ex3a()
print("Ex 3b:")
Ex3b()
print("Ex 3c:")
Ex3c()
print("Ex 3d:")
Ex3d()
print("Ex 3e:")
Ex3e()
print("Ex 3f:")
Ex3f()

#Ex 4
def factorial(n,m):
  result = 0
  if n == 0:
    n = 1
  for x in range(n,m+1):
    result *= x
  return result
factorial(0,20)
def Ex4a():
  resultLeft = 0
  resultRight = 0
  for x in range(0,11):
    for y in range(0,11):
      resultLeft +=  math.pow(x+y,2)
      resultRight += math.pow(x+2*y,2)
      if resultLeft < resultRight:
        print("the given statement is incorrect for all values x,y within the given domain.")
        return 
    print("the given statement is correct for all values x,y within the given domain.")
  return

def Ex4b():
  resultLeft = factorial(1,20)
  resultRight = 0
  for x in range(0,11):
    resultRight += factorial(0,x)
    if resultLeft > resultRight:
      print("the given statement is incorrect for all values x within the given domain.")
      return 
  print("the given statement is correct for all values x within the given domain.")
  return

def Ex4c():
  resultLeft = 0
  resultRight = math.pow(10,3)
  for x in range(0,11):
    resultLeft += 3*math.pow(x,2)
    if resultLeft < resultRight:
      print("the given statement is incorrect for all values x within the given domain.")
      return 
  print("the given statement is correct for all values x within the given domain.")
  return

def Ex4d():
  resultLeft = 0
  resultRight = math.pow(10,4)+2*math.pow(10,3)+math.pow(10,2)-math.pow(5,4)-2*math.pow(5,3)-math.pow(5,2)
  for x in range(5,11):
    resultLeft += 4*math.pow(x,3)+6*math.pow(x,2)+2*x
    if resultLeft <= resultRight:
      print("the given statement is incorrect for all values x within the given domain.")
      return 
  print("the given statement is correct for all values x within the given domain.")
  return

print("Ex 4a:")
Ex4a()
print("Ex 4b:")
Ex4b()
print("Ex 4c:")
Ex4c()
print("Ex 4d:")
Ex4d()

#Ex 5
print("Ex 5a: valid")
print("Ex 5b: valid")
print("Ex 5c: valid")
print("Ex 5d: invalid")