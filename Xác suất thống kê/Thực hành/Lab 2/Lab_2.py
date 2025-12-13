from fractions import Fraction
import random
from itertools import product
import itertools
from random import sample
def P(event, space):
    '''The probability of an event , given a sample space of
equiprobable outcomes.'''
    return Fraction(len(event & space), len(space))

D= {1,2,3,4,5,6}
even = {2,4,6}

print(P(even, D))


#Ex 1
def simultor_dicel1(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1%2==0 and die2%2==0:
        count += 1
    print(count)
    return float(count/n)
print(simultor_dicel1(100))

#Ex 2
def simultor_dicel2(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1%2==0 and die2%2 !=0:
        count += 1
    print(count)
    return float(count/n)
print(simultor_dicel2(100))

#Ex 3
def simultor_dicel3(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1== die2:
        count += 1
    print(count)
    return float(count/n)
print(simultor_dicel3(100))

#Ex 4
def simultor_dicel4(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1== 1 and die2 == 6:
        count += 1
    print(count)
    return float(count/n)
print(simultor_dicel4(100))

#Ex 5
def simultor_dicel5(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1 + die2 > 6:
        count += 1
    print(count)
    return float(count/n)
print(simultor_dicel5(100))

#Ex 6
def simualtor_poker1(n):
  Ranks = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K'}
  Suits = {'Spades' , 'Diamonds' , 'Clubs' ,'Hearts'}
  Cards = list(product(Ranks, Suits))
  poker_5 = list(itertools.combinations(Cards, 5))
  
  total_trials = 0
  total_successes = 0

  for _ in range(n):
    hand = sample(Cards, 5)  
        
    if all(card[1] == 'Hearts' for card in hand): 
      total_successes += 1
        
    total_trials += 1
    
  probability = total_successes / total_trials
  return probability


n_trials = 10000
experimental_prob = simualtor_poker1(n_trials)
print(f"Ex 6: {experimental_prob}")
#Ex 7 
def simualtor_poker2(n):
  Ranks = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K'}
  Suits = {'Spades' , 'Diamonds' , 'Clubs' ,'Hearts'}
  Cards = list(product(Ranks, Suits))
  poker_4 = list(itertools.combinations(Cards, 4))
  random.shuffle(poker_4)

  total_trials = 0
  total_successes = 0

  for _ in range(n):
    hand = sample(Cards, 4)  
    suits = set(card[0] for card in hand)
    if len(suits) == 4:  
      total_successes += 1
      
    total_trials += 1
    
  probability = total_successes / total_trials
  return probability

n_trials = 10000
experimental_prob = simualtor_poker2(n_trials)
print(f"Ex 7: {experimental_prob}")
#Ex 8
def cross(A, B):
 return {a + b for a in A for b in B}
White = cross('W','12345678')
Blue = cross('B','123456')
Red = cross('R','123456789')

White_combinations = list(itertools.combinations(White, 2))
print(len(White_combinations))
Blue_combinations = list(itertools.combinations(Blue, 2))
print(len(Blue_combinations))
Red_combinations = list(itertools.combinations(Red, 2))
print(len(Red_combinations))
urn_ = cross('W','12345678') | cross('B','123456') | cross('R','123456789')
len_urn = list(itertools.combinations(urn_, 2))
print(len(len_urn))

total = len(White_combinations) + len(Blue_combinations) + len(Red_combinations)


print(float((total/len(len_urn))*100))