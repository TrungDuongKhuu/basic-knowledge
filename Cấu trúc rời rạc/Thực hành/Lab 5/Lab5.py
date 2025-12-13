#Ex 1
import itertools
import math

def implies (a ,b):
    if a:
        return b
    else :
        return True

print("Ex 1:")
P ="You get good grade in the midterm exam"
Q ="You understand how to solve all the exercises in the book"
print("a) Propositional form: (~Q ∨ P) ∧ (~P ∨ Q)")
print("b) Propositional form: Q ∧ ~P")
print("c) Propositional form: ~Q ∨ P")

#Ex 2
def Ex2a(P,Q):
    a = P.split(" ")
    i = 1
    temp = ''
    while i < len(a):
      temp +=' '+ a[i]
      i += 1
    result = "If "+Q+" then "+str(a[0])+" will" +temp
    return result
def Ex2b(P,Q):
    a = P.split(" ")
    i = 1
    temp = ''
    while i < len(a):
      temp +=' '+ a[i]
      i += 1
    result = str(a[0])+" will"+temp+" if and only "+Q
    return result
print(Ex2a(P,Q))
print(Ex2b(P,Q))


#Ex 3
print("Ex3:")
print("a) Negation: (Q ∧ ~P) ∨ (P ∧ ~Q)")
print("Converse: (~P ∨ Q) ∧ (~Q ∨ P)")
print("Contrapositive: (P ∨ ~Q) ∧ (Q ∨ ~P)")

print("b) ")
print("c) Negation: Q ∧ ~P")
print("Converse: ~P ∨ Q")
print("Contrapositive: P ∨ ~Q")

#Ex 4
print("Ex4:")
print("a)")
print("P: p")
print("S1: q -> t")
print("S2: p -> t")
print("S1: r -> t")
print("C: t")

print("b)")
print("P = p")
print("Q = q")
print("S1 = r ^ ~q")
print("S2 = p -> (v ^ r)")
print("S3 = s ^ r")
print("S4 = ~s -> ~v")
print("C = v")


# Ex 5
print("Ex 5:")
def Ex5a():
  print("Ex 5a:")
  table = list(itertools.product([False, True], repeat=4))
  i = 0
  P = []
  Q = []
  R = []
  T = []
  print("P\t Q\t R\t T\t Q -> T\t\t P -> T\t\t R -> T\t\t")
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemT = temp[3]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    T.append(itemT)
    print(itemP,"\t" ,itemQ,"\t",itemR,"\t", itemT,"\t", implies(itemQ, itemT),"\t\t", implies(itemP, itemT),"\t\t", implies(itemR, itemT),"\t\t")
    i = i + 1

  j = 0
  premiseP = []
  premise1 = []
  premise2 = []
  premise3 = []
  conclusion = []
  while  j < len(P):
   premiseP.append(P[j])
   premise1.append(implies(Q[j], T[j]))
   premise2.append(implies(P[j], T[j]))
   premise3.append(implies(R[j], T[j]))
   conclusion.append(T[j])
   j = j + 1
  k = 0
  while  k < len(premise1):
    if premiseP[k] == True and premise1[k] == True and premise2[k] == True and premise3[k] == True and conclusion[k] == False:
      print("INVALID")
      return
    k = k + 1
  return print("VALID")

def Ex5b():
  print("Ex 5b:")
  table = list(itertools.product([False, True], repeat=5))
  i = 0
  P = []
  Q = []
  R = []
  S = []
  V = []
  print("P\t Q\t R\t S\t V\t ~Q\t ~S\t ~V\t  R->~Q\t\t\t R->S\t\t P -> (R->S)\t ~S->~V\t\t")
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemS = temp[3]
    itemV = temp[4]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    S.append(itemS)
    V.append(itemV)
    print(itemP,"\t" ,itemQ,"\t",itemR,"\t", itemS,"\t", itemV,"\t", not itemQ,"\t", not itemS,"\t",  not itemV,"\t", implies(itemR, not itemQ),"\t\t\t", implies(itemR, itemS),"\t\t", implies(itemP, implies(itemR, itemS)),"\t\t", implies(not itemS, not itemV),"\t\t")
    i = i + 1

  j = 0
  premiseP = []
  premiseQ = []
  premise1 = []
  premise2 = []
  premise3 = []
  premise4 = []
  conclusion = []
  while  j < len(P):
   premiseP.append(P[j])
   premiseQ.append(Q[j])
   premise1.append(implies(R[j], not Q[j]))
   premise2.append(implies(P[j], implies(R[j], S[j])))
   premise3.append(implies(R[j], S[j]))
   premise4.append(implies(not S[j], not V[j]))
   conclusion.append(V[j])
   j = j + 1
  k = 0
  while  k < len(premise1):
    if premiseP[k] == True and premiseQ[k] == True and premise1[k] == True and premise2[k] == True and premise3[k] == True and premise4[k] == True and conclusion[k] == False:
      print("INVALID")
      return
    k = k + 1
  return print("VALID")
Ex5a()
Ex5b()

#Ex 6
print("Ex 6: ")
A=[
 [2,0,5,0,3,0],
 [3,0,0,0,0,0],
 [0,6,2,0,5,0],
 [3,0,9,0,25,0],
 [0,0,2,4,5,0],
 [0,0,0,0,0,5]
 ]
def implies (a ,b):
    if a:
        return b
    else :
        return True
    
def isOdd(a):
  if a%2 != 0:
    return True
  return False

def isPrime(a):
  if a < 2:
    return False
  for i in range (2, int(math.sqrt(a))+1):
    if a%i == 0:
      return False 
  return True

def isSquare(a):
  if int(math.sqrt(a)) - math.sqrt(a) == 0:
    return True
  return False

def isGreater(a,b):
  return a > b 

def isEqual(a,b):
  return a == b 

def isAbove(a,b):
  if a[0] < b[0]:
    return True
  return False

def isLeftOf(a,b):
  return a[1] < b[1]

def Ex6a(A):
  print("Ex 6a: Exist a in A, ~isOdd(a) ^ isPrime(a) ?")
  for i in range (len(A)):
    for j in range (len(A[i])):
      if not isOdd(A[i][j]) and isPrime(A[i][j]):
        return True
  return False

def Ex6b(A):
  print("Ex 6b: For all a in A, isOdd(a) -> isSquare(a) ?")
  for i in range (len(A)):
    for j in range (len(A[i])):
      if not implies(isOdd(A[i][j]), isSquare(A[i][j])):
        return False
  return True

def Ex6c(A):
  print("Ex 6c: For all a in A, isOdd(a) -> isGreater(a,2) ?")
  for i in range (len(A)):
    for j in range (len(A[i])):
      if not implies(isOdd(A[i][j]), isGreater(A[i][j],2)):
        return False
  return True

def Ex6d(A):
  print("Ex 6c: Exist a in A, isPrime(a) -> ~ (isGreater(a,3) v isEqual(a,3)) ?")
  for i in range (len(A)):
    for j in range (len(A[i])):
      if implies(isPrime(A[i][j]), not (isGreater(A[i][j],3) and isEqual(A[i][j],3))):
        return True
  return False

def Ex6e(A):
      print("Ex 6e: Exist a in A, For all b in A, isLeftOf(a,b) ?")
      for row in A:
        for i in range(len(row)):
            current_element = (row[i], i)  # Store the element and its index
            is_leftmost = True
            for other_row in A:
                for j in range(len(other_row)):
                    other_element = (other_row[j], j)
                    if i < other_element[1] and not isLeftOf(current_element, other_element):
                        is_leftmost = False
                        break
                if not is_leftmost:
                    break
            if is_leftmost:
                return True
      return False

def Ex6f(A):
    print("Ex 6f: Exist a in A, for all b in A, isGreater(a,b) -> ~ isAbove(a,b) ?")
    for i in range(len(A)):
        for j in range(len(A[0])):
            a = A[i][j]
            satisfies_condition = True
            for k in range(len(A)):
                for l in range(len(A[0])):
                    b = A[k][l]
                    if isGreater(a, b) and isAbove((i, j), (k, l)):
                        satisfies_condition = False
                        break
                if not satisfies_condition:
                    break
            if satisfies_condition:
                return True
    return False

def Ex6g(A):
    print("Ex 6g: For all a in A, exist b in A, isPrime(a) and not isOdd(a) and isOdd(b) -> isAbove(ab) ?")
    for a in A:
        found_b = False
        for b in A:
            if implies(isPrime(a[0]) and not isOdd(a[0]) and isOdd(b[0]), isAbove(a, b)):
                found_b = True
                break
        if not found_b:
            return False
    return True

def Ex6h(A):
    print("Ex 6h: For all a, b in A, isSquare(a) ^ ~isOdd(a) ^ ~isOdd(b) ^ ~isEqual(a,b) -> isLeftOf(b, a) ?")
    for a in A:
        for b in A:
            if implies(isSquare(a[0]) and not isOdd(a[0]) and  not isOdd(b[0]) and not isEqual(a[0], b[0]), isLeftOf(b, a)):
                continue
            else:
                return False
    return True

print(Ex6a(A))
print(Ex6b(A))
print(Ex6c(A))
print(Ex6d(A))
print(Ex6e(A))
print(Ex6f(A))
print(Ex6g(A))
print(Ex6f(A))
