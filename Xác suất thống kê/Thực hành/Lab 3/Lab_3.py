from fractions import Fraction
import itertools

def P(event , space):
 return Fraction(len(event & space), len(space))

def cross(A, B):  
 return {a + b for a in A for b in B}

#Example
# S = {'BB', 'BG', 'GB', 'GG'}

# B = {s for s in S if 'B' in s}
# A_B = {s for s in B if s.count('B')==2}

# P_B_Example = P(B, S)
# P_A_B_Example = P(P_B_Example, S)

# P_A_with_B = P_A_B_Example/P_B_Example
# print(P_A_with_B)


# #Ex 1
print("Ex 1:")
#1a) Performance probability space of the problem through the variable S
# S = {'MMM', 'MMF', 'MFM','FMM','FFF','FFM','FMF','MFF'}
genders = ['M', 'F']
combinations = list(itertools.combinations(genders * 3, 3))
S = [''.join(combination) for combination in combinations]

S = set(S)
print("1a) Probability space of S : ", S)
#1b) Determine the number of elements in the probability space S.
num_element = len(S)
print("1b) Number of elements in the probability space S: ", num_element)
#1c) B is the event that there is at least one female cat. List the elements
# of B and save to variable B.
B = {s for s in S if 'F' in s}
print("1c) Element in B", B)
#1d) Let A is the event that all three cats are female. List elements of event
#  A and save to variable A.
A = {s for s in B if s.count('F')==3}
print("1d) Element in A", A)
#1e) Calculate the probability that all three cats are female under the condi-
#tion that at least one cat is a female.
P_B = P(B, S)
print(P_B)
P_A_B = P(A,S)
print(P_A_B)
P_all_F = P_A_B/P_B
print("1e) The probability that all three cats are female: ", P_all_F)

# Ex 2 
print("Ex 2:")
S = [('Thanh', 'Nữ'), ('Hồng', 'Nữ'), ('Thương', 'Nữ'), 
      ('Đào', 'Nữ'), ('My', 'Nữ'), ('Yến', 'Nữ'), 
      ('Hạnh', 'Nữ'),('My', 'Nữ'), ('Vy', 'Nữ'), ('Tiên', 'Nữ'), 
      ('Thanh', 'Nam'), ('Thanh', 'Nam1'), ('Bình', 'Nam'), 
      ('Nhật', 'Nam'), ('Hào', 'Nam'), ('Đạt', 'Nam'), ('Minh', 'Nam')]

#a List elements of event A and store in variable A.
A = {s for s in S if 'Thanh' in s}
print("2a) Element in A: ", A)
#b List the elements of event B and save to variable B.
B = []
for s in S:
    if 'Nữ' in s:
        B.append(s)
# B = {s for s in S if 'Nu' in s}
print("2b) B'size: ",len(B))
print("2b) Element in B", B)
#2c) List the elements of the event A ∩ B and store it in the variable A_B.
A_B = {s for s in A if 'Nữ' in s}
print("2c) Element in A_B: ", A_B)
#2d) Calculate the probability of the three above events and stored in three
# variables P_A, P_B, P_A_B respectively.
print("2d) ")
P_A = Fraction(len(A),len(S))
print("the probability A: ", P_A)
P_B = Fraction(len(B),len(S))
print("the probability B: ",P_B)
P_A_B = Fraction(len(A_B),len(S))
print("the probability A_B: ",P_A_B)
#2e) Calculate the probability that the called student’s name is “Thanh”
#under the condition that “this is a female”.
P_probability = P_A_B/P_B
print("2e) the probability that the called student's name is “Thanh” under the condition that “this is a female: ",P_probability)


# Ex 3
print("Ex 3:")
Ranks = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K'}
Suits = {'♡', '♢', '♣', '♠'}
Cards = list(itertools.product(Ranks , Suits))
#3a) Create a set Cards to store cards in the form of ‘10♠’, ‘10♡’, ‘10♢’, ‘10♣’,
# ‘1♠’, ‘1♡’, ‘1♢’, ....
print("3a) ")
print("Number of Cards: ",len(Cards))
print("Deck of playing cards")
for i in Cards:
      print(i)
#3b) Randomly collect 3 cards, save the elements in variable B.
# print("3b) Randomly collect 3 cards, save the elements in variable B: ")
print("3b) ")
B = list(itertools.combinations(Cards,3))

print(len(B))
# for i in B:
#    print(i)
#3c) (c) A1 is the event that 3 cards include 1 or 2 K. Save the elements of event
# A1 to variable A1.
print("3c) ")
A1 = []
for combination in B:
    count_K = sum(1 for card in combination if 'K' in card)
    if count_K == 1 or count_K == 2:
        A1.append(combination)
print("Combinations with 1 or 2 'K' cards:")

print(len(A1))
# for card in A1:
#     print(card)

#3d) A2 is the event that 3 cards include at least 1 K. Save the elements of
# event A2 into variable A2.
print("3d) ")
A2 = []
for combination in B:
    count_K = sum(1 for card in combination if 'K' in card)
    if count_K == 1 or count_K == 2 or count_K == 3:
        A2.append(combination)
print("Combinations at least 1 'K' cards:")
print(len(A2))
# for card in A2:
#     print(card)

#3e)  Calculate the probability of two events A1 and A2. (Hint: P(A1) =
#  0.2172; P(A2) = 0.2174)
B = set(B)
A1 = set(A1)
A2 = set(A2)
P_A1 = P(A1,B)
P_A2 = P(A2,B)
print("3e) probability of A1: ", P_A1)
print("3e) probability of A1: ", float(P_A1))
print("3e) probability of A2: ", P_A2)
print("3e) probability of A2: ", float(P_A2))

