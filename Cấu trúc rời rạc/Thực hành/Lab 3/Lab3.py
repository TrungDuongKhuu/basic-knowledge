def domainD(A):
  temp = A.split()
  result = ''
  if temp[0] == 'For' and temp[1] == 'all':
    i = 2
    while i < len(temp):
      if temp[i] == ',':
        return result
      result += ' ' + temp[i]
      i = i + 1
  elif temp[0] == 'There' and temp[1] == 'is':
     i = 5
     while i < len(temp):
      if temp[i] == ',':
        return result
      result += ' ' + temp[i]
      i = i + 1
  elif temp[0] == 'Exist':
    i = 1
    while i < len(temp):
      if temp[i] == ',':
        return result
      result += ' ' + temp[i]
      i = i + 1

def predicateP(A):
  temp = A.split()
  result = ''
  a = 0
  i = 0
  while i < len(temp):
    if temp[i] == ',':
      a = i + 2
      break
    i = i + 1
  while a < len(temp):
    if temp[a] == 'then':
      break
    result += ' ' + temp[a]
    a = a + 1
  return result

def form(A):
  temp = A.split()
  if temp[0] == 'For' and temp[1] == 'all':
    result = "Formal form : For all x in D, P(x)"
    return result
  elif temp[0] == 'There' and temp[1] == 'is':
    result = "Formal form : There is at least one x in D, P(x)"
    return result
  elif temp[0] == 'Exist':
    result = "Formal form : Exist x in D, P(x)"
    return result

def Ex1(A):
  print ("D is '",domainD(A), "'")
  print ("P is '",predicateP(A), "'")
  print(form(A))

#Ex 1
a = "For all fishes , they need water to survive."
b = "Exist a person , who is left handed"
c = "Exist an employee in the company , who is late to work everyday."
d = "For all fishes in this pond , they are Koi fish."
e = "There is at least one creature in the ocean , it can live on land"
f = "Every students in class A did not pass the test"
print("Ex 1:")
print(Ex1(a))
print(Ex1(b))
print(Ex1(c))
print(Ex1(d))
print(Ex1(e))
#1f
print ("D is ’students in class A ’")
print ("P is ’did not pass the test ’")
print ("Formal form : Every x in D, P(x)")

#Ex 2
def formalConvert(S):
    F = "For all x in D, P"
    D = domainD(S)
    P = predicateP(S)
    F = form(S)
    return D, P, F

print("Ex 2:")
Da, Pa, Fa = formalConvert(a)
print("D:", Da)
print("P:", Pa)
print("Formal form:", Fa)
Db, Pb, Fb = formalConvert(b)
print("D:", Db)
print("P:", Pb)
print("Formal form:", Fb)
D, P, F = formalConvert(c)
print("D:", D)
print("P:", P)
print("Formal form:", F)
D, P, F = formalConvert(d)
print("D:", D)
print("P:", P)
print("Formal form:", F)
D, P, F = formalConvert(e)
print("D:", D)
print("P:", P)
print("Formal form:", F)

#Ex 3
a = "For all people , if they are blond then they are westerners."
b = "Exist a person , whose hair is black but is a westerner."
c = "For all students , if they study correctly then they have high score."
d = "For every mammal , if they live in the sea then they are either dolphins or whales."
e = "For every bird , if they don’t have wings and can swim then they are pengins."
f = "Exist a bird , who have wing but can’t fly."
def domainPQ(A):
  temp = A.split()
  result = ''
  if temp[0] == 'For' and temp[1] == 'all':
    i = 2
    while i < len(temp):
      if temp[i] == ',':
        return result
      result += ' ' + temp[i]
      i = i + 1
  elif temp[0] == 'For' and temp[1] == 'every':
    i = 2
    while i < len(temp):
      if temp[i] == ',':
        return result
      result += ' ' + temp[i]
      i = i + 1
  elif temp[0] == 'Exist':
    i = 1
    while i < len(temp):
      if temp[i] == ',':
        return result
      result += ' ' + temp[i]
      i = i + 1

def predicateP(A):
  temp = A.split()
  result = ''
  a = 0
  i = 0
  while i < len(temp):
    if temp[i] == ',':
      a = i + 3
      break
    i = i + 1
  while a < len(temp):
    if temp[a] == 'then':
      break
    elif temp[a] == 'but':
      break
    result += ' ' + temp[a]
    a = a + 1
  return result

def predicateQ(A):
  temp = A.split()
  result = ''
  a = 0
  i = 0
  while i < len(temp):
    if temp[i] == 'then':
      a = i + 2
      break
    elif temp[i] == 'but':
      a = i + 1
      break
    i = i + 1
  while a < len(temp):
    result += ' ' + temp[a]
    a = a + 1
  return result

def formPQ(A):
  temp = A.split()
  if temp[0] == 'For' and temp[1] == 'all':
    result = "Formal form : For all x in D, P(x) then Q(x)"
    return result
  elif temp[0] == 'For' and temp[1] == 'every':
    result = "Formal form : For every x in D, P(x) then Q(x)"
    return result
  elif temp[0] == 'Exist':
    result = "Formal form : Exist x in D, P(x) but Q(x)"
    return result

def formalConvertPQ(S):
    D = domainPQ(S)
    P = predicateP(S)
    Q = predicateQ(S)
    F = formPQ(S)
    return D, P, Q, F
print("Ex 3a:")
print ("D is ’all people ’")
print ("P is ’are blond ’")
print ("Q is ’are westerners ’")
print ("Formal form : for all x in D, P(x) then Q(x)")

print("Ex 3b:")
print ("D is ’a person ’")
print ("P is ’hair is black ’")
print ("Q is ’is a westerner. ’")
print ("Formal form : exist x in D, P(x) but Q(x)")

print("Ex 3c:")
print ("D is ’all students ’")
print ("P is ’study correctly ’")
print ("Q is ’have high score ’")
print ("Formal form : for all x in D, P(x) then Q(x)")

print("Ex 3d:")
print ("D is ’mammal’")
print ("P is ’live in the sea ’")
print ("Q is ’are either dolphins or whales ’")
print ("Formal form : for every x in D, P(x) then Q(x)")

print("Ex 3e:")
print ("D is 'bird")
print ("P is ’don’t have wings and can swim ’")
print ("Q is ’are penguins.’")
print ("Formal form : for every x in D, P(x) then Q(x)")

print("Ex 3f:")
print ("D is ’bird ’")
print ("P is ’have wing ’")
print ("Q is ’can’t fly. ’")
print ("Formal form : exist x in D, P(x) but Q(x)")

print("Ex 4:")
D, P, Q, F = formalConvertPQ(a)
print("D:", D)
print("P:", P)
print("Q:", Q)
print("Formal form:", F)
D, P, Q, F = formalConvertPQ(b)
print("D:", D)
print("P:", P)
print("Q:", Q)
print("Formal form:", F)
D, P, Q, F = formalConvertPQ(c)
print("D:", D)
print("P:", P)
print("Q:", Q)
print("Formal form:", F)
D, P, Q, F = formalConvertPQ(d)
print("D:", D)
print("P:", P)
print("Q:", Q)
print("Formal form:", F)
D, P, Q, F = formalConvertPQ(e)
print("D:", D)
print("P:", P)
print("Q:", Q)
print("Formal form:", F)
D, P, Q, F = formalConvertPQ(f)
print("D:", D)
print("P:", P)
print("Q:", Q)
print("Formal form:", F)

#Ex 5 
print("Ex 5:")
a = "Exist fish , they not need water to survive."
b = "For all people , who are not left handed"
c = "For all employees in the company , who are not late to work everyday."
d = "Exist fish in this pond , they is not Koi fish."
e = "For all creatures in the ocean , they can not live on land"
f = "Exist student in class A pass the test"
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

#Ex 6
print("Ex 6:")
print (" Negation : There is a person , he/she is blond but he/she is not westerner ")
print (" Contrapositive : For all people , if they are not blond then they are not westerners.")
print (" Converse : For all people , if they are westerners , they are blond ")
print (" Invert : For all people ,  if they are not westerners , they are not blond ")

print (" Negation : For all people ,hair are black but is not a westerner ")
print (" Contrapositive : Exist a person , whose hair is not black and they is not westerners.")
print (" Converse : Exist a person , who is a westerner and they are black ")
print (" Invert : Exist a person ,  who are not westerners and they are not black ")

print (" Negation : There is a student , he/she study correctly then he/she do not have high score")
print (" Contrapositive : For all students , if they don't study correctly then they don't have high score.")
print (" Converse : For all students , if they have high score , they study correctly ")
print (" Invert : For all students ,  if they don't have high score , they don't study correctly ")

print (" Negation : There is a mammal , it they live in the sea but it is not either dolphins or whales")
print (" Contrapositive : For all mammal , if they don't live in the sea then they are not either dolphins or whales..")
print (" Converse : For all mammal , if they are either dolphins or whales , they live in the sea")
print (" Invert : For all mammal ,  if  they are not either dolphins or whales , they don't live in the sea ")

print (" Negation : There is a bird , if they don’t have wings and can swim but they is not pengin.")
print (" Contrapositive : For all birds , if they have wings and can not swim then they are pengins.")
print (" Converse : For all birds , if they are pengins , they don't have wings and can not swim")
print (" Invert : For all birds ,  if they are not pengins , they have wings and can not swim")

print (" Negation : For all birds ,they have wing but can fly ")
print (" Contrapositive : Exist a bird , whose don't have wing and they can fly")
print (" Converse : Exist a bird , who can't fly but they have wing ")
print (" Invert : Exist a bird ,  who can fly but they don't have wing ")