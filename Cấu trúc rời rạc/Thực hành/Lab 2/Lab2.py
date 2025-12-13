import itertools
def implies (a ,b):
    if a:
        return b
    else :
        return True

def equivalent (a ,b):
    if a == b:
        return True
    else :
        return False

def Isequivalent (a ,b):
    i = 0
    while i < len(a):
        if(a[i]!= b[i]):
            return print("Inequivalent")
        i = i + 1
    return print("Equivalent")

#Ex 2
print("Ex 2")
P = [True, True, False, False]
Q = [True, False, True, False]

def tableEx2 (x, y):
  i = 0
  print("P\t Q\t R=lLImplies(P,Q)\t R=lLAnd(P,Q)\t R=lLAnd(P,Q)\t R=lLXor(P,Q)\t R=lLNot(P)\t R=lLEquivalent(P,Q)\t")
  while i < len(x) or i < len(y):
    print(x[i],"\t" ,y[i],"\t", implies(x[i], y[i]),"\t\t\t" , x[i] and y[i],"\t\t" ,x[i] or y[i],"\t\t", x[i] ^ y[i],"\t\t", not x[i],"\t\t", equivalent(x[i], y[i]),"\t\t")
    i = i + 1

tableEx2(P, Q)

#Ex 3
print("Ex 3")
n = 3
tableEx3 = list(itertools.product([False, True], repeat=n))
def ExerciseA(x):
  print("Ex 3a:")
  print("p ∧ q → r")
  i = 0
  print("P\t Q\t R\t P^Q\t P^Q->R")
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    print(itemP,"\t" ,itemQ,"\t",itemR,"\t",itemP and itemQ,"\t", implies(itemP and itemQ, itemR),"\t\t\t")
    i = i + 1
def ExerciseB(x):
  print("Ex 3b:")
  print("r → p ∧ q")
  i = 0
  print("P\t Q\t R\t P^Q\t R->P^Q")
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    print(itemP,"\t" ,itemQ,"\t",itemR,"\t",itemP and itemQ,"\t", implies(itemR, itemP and itemQ),"\t\t\t")
    i = i + 1
ExerciseA(tableEx3)
ExerciseB(tableEx3)

#Ex 4
print("Ex 4")
tablePQ = list(itertools.product([False, True], repeat=2))
tablePQR = list(itertools.product([False, True], repeat=3))
tablePQRT = list(itertools.product([False, True], repeat=4))
def Ex4a (x):
  # p ∨ q → p ∧ q → ¬p ∨ ¬q
  print("Ex 4a:")
  print("p\t q\t ~p\t ~q\t p ∨ q\t p ∧ q\t ~p V ~q\t  p ∨ q → p ∧ q\t\t p ∨ q → p ∧ q → ¬p ∨ ¬q")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    print(itemP,"\t",
          itemQ,"\t",
          not itemP,"\t",
          not itemQ,"\t",
          itemP or itemQ,"\t",
          itemP and itemQ,"\t",
          (not itemP) or (not itemQ),"\t\t",
          implies(itemP or itemQ, itemP and itemQ),"\t\t\t",
          implies(implies(itemP or itemQ, itemP and itemQ), (not itemP) or (not itemQ)),"\t\t")
    i = i + 1

def Ex4b (x):
  print("Ex 4b:")
  print("p\t q\t r\t ~p\t q ∧ r\t ¬p ∨ (q ∧ r)\t ¬p ∨ (q ∧ r) → r")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    print(itemP,"\t",
          itemQ,"\t",
          itemR,"\t",
          not itemP,"\t",
          itemQ and itemR,"\t",
          not itemP or (itemQ and itemR),"\t\t",
          implies(not itemP or (itemQ and itemR), itemR),"\t")
    i = i + 1

def Ex4c (x):
  print("Ex 4c:")
  print("p\t q\t r\t (p → q)\t (q → r)\t (p → q) ∧ (q → r)")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    print(itemP,"\t",
          itemQ,"\t",
          itemR,"\t",
          implies(itemP, itemQ),"\t\t",
          implies(itemQ, itemR),"\t\t",
          implies(itemP, itemQ) and implies(itemQ, itemR),"\t")
    i = i + 1

def Ex4d(x):
  print("Ex 4d:")
  #(p ∨ (q ∧ r)) ↔ ((p ∨ q) ∧ (p ∨ r))
  print("p\t q\t r\t q ∧ r\t\t p ∨ q\t\t p ∨ r\t\t p ∨ (q ∧ r)\t (p ∨ q) ∧ (p ∨ r)\t p ∨ (q ∧ r)) ↔ ((p ∨ q) ∧ (p ∨ r)\t")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    print(itemP,"\t",
          itemQ,"\t",
          itemR,"\t",
          itemQ and itemR,"\t\t",
          itemP or itemQ,"\t\t",
          itemP and itemR,"\t\t",
          itemP or (itemQ and itemR),"\t\t",
          (itemP or itemQ) and (itemP and itemR),"\t\t\t",
          equivalent(itemP or (itemQ and itemR),(itemP or itemQ) and (itemP and itemR)),"\t\t")
    i = i + 1

def Ex4e (x):
  print("Ex 4e:")
  print("p\t q\t r\t t\t ~r\t p ∨ q\t ¬r ∨ t\t\t p ∨ q → ¬r ∨ t\t")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemT = temp[3]
    print(itemP,"\t",
          itemQ,"\t",
          itemR,"\t",
          itemT,"\t",
          not itemR, "\t",
          itemP or itemQ,"\t",
          not itemR or itemT,"\t\t",
          implies(itemP or itemQ, not itemR or itemT),"\t")
    i = i + 1

def Ex4f (x):
  print("Ex 4f:")
  print("p\t q\t r\t t\t (r → t)\t p ∨ t\t p ∨ t → q\t p ∨ t → q → (r → t)")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemT = temp[3]
    print(itemP,"\t",
          itemQ,"\t",
          itemR,"\t",
          itemT,"\t",
          implies(itemR, itemT),"\t\t",
          itemP or itemT,"\t",
          implies(itemP or itemT,itemQ),"\t\t",
          implies(implies(itemP or itemT,itemQ),  implies(itemR, itemT)),"\t")
    i = i + 1

def Ex4g (x):
  print("Ex 4g:")
  #(p ∨ (q ∧ r)) ↔ (((p ∨ q) ∧ (p ∨ r)) ∧ (t ∨ ¬t))
  print("p\t q\t r\t t\t ~t\t (q ∧ r)\t (p ∨ q)\t (p ∨ r)\t (t ∨ ¬t)\t (p ∨ (q ∧ r))\t ((p ∨ q) ∧ (p ∨ r))\t (((p ∨ q) ∧ (p ∨ r)) ∧ (t ∨ ¬t))\t (p ∨ (q ∧ r)) ↔ (((p ∨ q) ∧ (p ∨ r)) ∧ (t ∨ ¬t))")
  i = 0
  while i < len(x):
    temp = x[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemT = temp[3]
    print(itemP,"\t",
          itemQ,"\t",
          itemR,"\t",
          itemT,"\t",
          not itemT, "\t",
          itemQ and itemR,"\t\t",
          itemP or itemQ,"\t\t",
          itemP or itemR,"\t\t",
          itemT or (not itemT),"\t\t",
          itemP or (itemQ and itemR),"\t\t",
          (itemP or itemQ) and (itemP or itemR),"\t\t\t",
          (itemP or itemQ) and (itemP or itemR) and (itemT or (not itemT)),"\t\t\t\t\t",
          equivalent((itemP or (itemQ and itemR)), ((itemP or itemQ) and (itemP or itemR) and (itemT or (not itemT)))),"\t\t\t")
    i = i + 1

Ex4a(tablePQ)
Ex4b(tablePQR)
Ex4c(tablePQR)
Ex4d(tablePQR)
Ex4e(tablePQRT)
Ex4f(tablePQRT)
Ex4g(tablePQRT)

#Ex 5
def Ex5a():
  tableLeft = list(itertools.product([False, True], repeat=1))
  tableRight = list(itertools.product([not not False,not not True], repeat=1))
  print("Ex 5a:") 
  print(tableLeft)
  print(tableRight)
  return Isequivalent(tableLeft, tableRight)

#¬(¬q ∧ p) ∧ (q ∨ p) ≡ q
def Ex5b():
  table = list(itertools.product([False, True], repeat=2))
  i = 0
  P = []
  Q = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    P.append(itemP)
    Q.append(itemQ)
    i = i + 1

  j = 0
  tableLeft = []
  while  j < len(P):
   tableLeft.append(not (not Q[j] and P[j]) and (Q[j] or P[j]))
   j = j + 1
  print("Ex 5b:") 
  print(tableLeft)
  print(Q)
  return Isequivalent(tableLeft, Q)

#¬(p ∨ q) ≡ (¬p ∨ ¬q)
def Ex5c():
  table = list(itertools.product([False, True], repeat=2))
  i = 0
  P = []
  Q = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    P.append(itemP)
    Q.append(itemQ)
    i = i + 1

  j = 0
  tableLeft = []
  tableRight = []
  while  j < len(P):
   tableLeft.append(not (P[j] or Q[j]))
   tableRight.append((not P[j] or not Q[j]))
   j = j + 1
  print("Ex 5c:") 
  print(tableLeft)
  print(tableRight)
  return Isequivalent(tableLeft, tableRight)

#(p ∨ q) → r ≡ (p → r) ∧ (q → r)
def Ex5d():
  table = list(itertools.product([False, True], repeat=3))
  i = 0
  P = []
  Q = []
  R = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    i = i + 1

  j = 0
  tableLeft = []
  tableRight = []
  while  j < len(P):
   tableLeft.append(implies((P[j] or Q[j]),R[j]))
   tableRight.append(implies(P[j],R[j]) and implies(Q[j],R[j]))
   j = j + 1
  print("Ex 5d:") 
  print(tableLeft)
  print(tableRight)
  return Isequivalent(tableLeft, tableRight)

#¬(p ∧ q) ≡ (¬p ∧ ¬q)
def Ex5e():
  table = list(itertools.product([False, True], repeat=2))
  i = 0
  P = []
  Q = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    P.append(itemP)
    Q.append(itemQ)
    i = i + 1

  j = 0
  tableLeft = []
  tableRight = []
  while  j < len(P):
   tableLeft.append(not (P[j] and Q[j]))
   tableRight.append(not P[j] and  not Q[j])
   j = j + 1
  print("Ex 5d:") 
  print(tableLeft)
  print(tableRight)
  return Isequivalent(tableLeft, tableRight)

#(p ∨ ¬q) → ¬p ≡ (p ∨ (¬q)) → ¬p
def Ex5e():
  table = list(itertools.product([False, True], repeat=2))
  i = 0
  P = []
  Q = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    P.append(itemP)
    Q.append(itemQ)
    i = i + 1

  j = 0
  tableLeft = []
  tableRight = []
  while  j < len(P):
   tableLeft.append(implies((P[j] or not Q[j]), not P[j]))
   tableRight.append(implies((P[j] or (not Q[j])), not P[j]))
   j = j + 1
  print("Ex 5e:") 
  print(tableLeft)
  print(tableRight)
  return Isequivalent(tableLeft, tableRight)


#¬(p ∨ q) ≡ (¬p ∧ ¬q)
def Ex5f():
  table = list(itertools.product([False, True], repeat=2))
  i = 0
  P = []
  Q = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    P.append(itemP)
    Q.append(itemQ)
    i = i + 1

  j = 0
  tableLeft = []
  tableRight = []
  while  j < len(P):
   tableLeft.append(not (P[j] or Q[j]))
   tableRight.append(not P[j] and not Q[j])
   j = j + 1
  print("Ex 5f:") 
  print(tableLeft)
  print(tableRight)
  return Isequivalent(tableLeft, tableRight)

Ex5a()
Ex5b()
Ex5c()
Ex5d()
Ex5e()
Ex5f()

#Ex 6
def Ex6a():
  print("Ex 6a:")
  table = list(itertools.product([False, True], repeat=4))
  i = 0
  P = []
  Q = []
  R = []
  S = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemS = temp[3]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    S.append(itemS)
    i = i + 1

  j = 0
  premise1 = []
  premise2 = []
  premise3 = []
  conclusion = []
  while  j < len(P):
   premise1.append(implies(P[j], R[j]))
   premise2.append(implies(not P[j], Q[j]))
   premise3.append(implies(Q[j], S[j]))
   conclusion.append(implies(not R[j], S[j]))
   j = j + 1
  k = 0
  while  k < len(premise1):
    if premise1[k] == True and premise2[k] == True and premise3[k] == True and conclusion[k] == False:
      print("INVALID")
      return
    k = k + 1
  return print("VALID")

def Ex6b():
  print("Ex 6b:")
  table = list(itertools.product([False, True], repeat=5))
  i = 0
  P = []
  Q = []
  R = []
  S = []
  T = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemS = temp[3]
    itemT = temp[4]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    S.append(itemS)
    T.append(itemT)
    i = i + 1

  j = 0
  premise1 = []
  premise2 = []
  premise3 = []
  premise4 = []
  conclusion = []
  while  j < len(P):
   premise1.append(implies(P[j],(implies(Q[j], R[j]))))
   premise2.append(P[j] or S[j])
   premise3.append(implies(T[j], Q[j]))
   premise4.append(not S[j])
   conclusion.append(implies(not R[j], not T[j]))
   j = j + 1

  k = 0
  while  k < len(premise1):
    if premise1[k] == True and premise2[k] == True and premise3[k] == True and premise4[k] == True and conclusion[k] == False:
      print("INVALID")
      return
    k = k + 1
  return print("VALID")

def Ex6c():
  print("Ex 6c:")
  table = list(itertools.product([False, True], repeat=4))
  i = 0
  P = []
  Q = []
  R = []
  S = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemS = temp[3]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    S.append(itemS)
    i = i + 1

  j = 0
  premise1 = []
  premise2 = []
  premise3 = []
  conclusion = []
  while  j < len(P):
   premise1.append(implies(P[j], Q[j]))
   premise2.append(not R[j] or Q[j])
   premise3.append(P[j] or R[j])
   conclusion.append(implies(not Q[j], S[j]))
   j = j + 1
  k = 0
  while  k < len(premise1):
    if premise1[k] == True and premise2[k] == True and premise3[k] == True and conclusion[k] == False:
      print("INVALID")
      return
    k = k + 1
  return print("VALID")

def Ex6d():
  print("Ex 6d:")
  table = list(itertools.product([False, True], repeat=4))
  i = 0
  P = []
  Q = []
  R = []
  S = []
  while i < len(table):
    temp = table[i]
    itemP = temp[0]
    itemQ = temp[1]
    itemR = temp[2]
    itemS = temp[3]
    P.append(itemP)
    Q.append(itemQ)
    R.append(itemR)
    S.append(itemS)
    i = i + 1

  j = 0
  premise1 = []
  premise2 = []
  premise3 = []
  premise4 = []
  conclusion = []
  while  j < len(P):
   premise1.append(P[j])
   premise2.append(implies(P[j], R[j]))
   premise3.append(implies(P[j],(Q[j] or not R[j])))
   premise4.append(not Q[j] or not S[j])
   conclusion.append(S[j])
   j = j + 1
  k = 0
  while  k < len(premise1):
    if premise1[k] == True and premise2[k] == True and premise3[k] == True and premise4[k] == True and conclusion[k] == False:
      return print("INVALID")
    k = k + 1
  return print("VALID")

Ex6a()
Ex6b()
Ex6c()
Ex6d()