import itertools
import random
def cross(A,B):
    '''The set of ways of concatenating one item from
collection A with one from B.'''
    return {a+b for a in A for b in B}
#Ex 1 
def Ex1a(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1 == die2:
        count += 1
    print("1a) ",count)
    return float(count/n)
print("1a) ",Ex1a(100))

def Ex1b(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1 != die2:
        count += 1
    print("1b) ",count)
    return float(count/n)
print("1b) ",Ex1b(100))

def Ex1c(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1%2 == 0 and die2%2==0:
        count += 1
    print("1c) ", count)
    return float(count/n)
print("1c) ",Ex1c(100))

def Ex1d(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1%2 != 0 and die2%2 !=0:
        count += 1
    print("1d) ", count)
    return float(count/n)
print("1d) ", Ex1d(100))

def Ex1e(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1%2 == 0 and die2%2 !=0:
        count += 1
    print("1e) ", count)
    return float(count/n)
print("1e) ",Ex1e(100))

def Ex1f(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1 == 6 and die2 == 6:
        count += 1
    print("1f) ", count)
    return float(count/n)
print("1f) ", Ex1f(100))

def Ex1g(n):
    count = 0
    for i in range(n):
      die1 = random.randint(1,6)
      die2 = random.randint(1,6)
      if die1 + die2 > 10:
        count += 1
    print("1g) ", count)
    return float(count/n)
print("1g) ", Ex1g(100))

# #Ex 2
def checkRedWhite(n):
    count_red = 0
    count_white = 0
    for i in n:
        if(i[0]=='W'):
            count_white += 1
        elif (i[0] == 'R'):
            count_red += 1
    return count_white == 2 and count_red == 1

def Ex2a(n):
    count = 0
    urn = cross('B','12') | cross('R','123') | cross ( 'W','12345')
    U3 = list(itertools.combinations(urn, 3))
    for i in range(n): 
        random_index= random.randint(0,len(U3)-1)
        i = U3[random_index]
        if (i[0][0] == i[1][0] and i[1][0] == i[2][0] and i[2][0] == i[0][0]):
            count+=1
            # print(i)
    print("2a) ", count)
    return float(count/n)
    
print("2a) ", Ex2a(100))

def Ex2b(n):
    count = 0
    urn = cross('B','12') | cross('R','123') | cross ( 'W','12345')
    U3 = list(itertools.combinations(urn, 3))
    for i in range(n): 
        random_index= random.randint(0,len(U3)-1)
        i = U3[random_index]
        if (i[0][0] != i[1][0] and i[1][0] != i[2][0] and i[2][0] != i[0][0]):
            count+=1
            # print(i)
    print("2b) ", count)
    return float(count/n)
    
print("2b) ", Ex2b(100))

def Ex2c(n):
    count = 0
    urn = cross('B','12') | cross('R','123') | cross ( 'W','12345')
    U3 = list(itertools.combinations(urn, 3))
    for i in range(n): 
        random_index= random.randint(0,len(U3)-1)
        i = U3[random_index]
        if (i[0][0] == i[1][0] != i[2][0] or i[1][0] == i[2][0] != i[0][0] or i[2][0] == i[0][0] != i[1][0]):
            count+=1
            # print(i)
    print("2c) ", count)
    return float(count/n)
    
print("2c) ", Ex2c(10))

def Ex2d(n):
    count = 0
    urn = cross('B','12') | cross('R','123') | cross ( 'W','12345')
    U3 = list(itertools.combinations(urn, 3))
    for i in range(n): 
        random_index= random.randint(0,len(U3)-1)
        i = U3[random_index]
        if(checkRedWhite(i)):
            count += 1
            # print(i)
    print("2d) ", count)
    return float(count/n)
    
print("2d) ", Ex2d(100))

def Ex2e(n):
    count = 0
    urn = cross('B','12') | cross('R','123') | cross ( 'W','12345')
    U3 = list(itertools.combinations(urn, 3))
    for i in range(n): 
        random_index= random.randint(0,len(U3)-1)
        i = U3[random_index]
        if (i[0][0] == i[1][0] == i[2][0] == 'W'):
            count+=1
            # print(i)
    print("2e) ", count)
    return float(count/n)
    
print("2e) ", Ex2e(100))


# # Ex 3
# # Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
# # Suits = {'♡', '♢', '♣', '♠'}
# # Cards = list(itertools.product(Ranks, Suits))
# # print(len(Cards))
# # for i in Cards:
# #     print(i)
def checkSameValue(n):
    first_card = n[0]
    for i in n:
        if i[0] != first_card[0]:
            return False
    return True

def checkNumber(n):
    for i in n:
        if i[0] in ['J','Q', 'K']:
            return False
    return True

def checkFace(n):
    for i in n:
        if(i[0] in range(1,11)):
            return False
    return True

def checkSameColor(n):
    count = 0
    count1 = 0
    for i in n:
        if i[1] == '♡' or i[1] == '♢':           
            count+=1
        elif i[1] == '♠' or i[1] == '♣':
            count1+=1
    return count == 4 or count1 == 4

def Ex3a (n):
    count = 0
    Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
    Suits = {'♡', '♢', '♣', '♠'}
    Cards = list(itertools.product(Ranks, Suits))
    U4 = list(itertools.combinations(Cards, 4))
    for i in range(n): 
        random_index= random.randint(0,len(U4)-1)
        i = U4[random_index]
        if (i[0][1] == i[1][1] == i[2][1]== i[3][1]):
            count+=1
            # print(i)
    print("3a) ", count)
    return float(count/n)    

print("3a) ", Ex3a(100))

def Ex3b (n):
    count = 0
    Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
    Suits = {'♡', '♢', '♣', '♠'}
    Cards = list(itertools.product(Ranks, Suits))
    U4 = list(itertools.combinations(Cards, 4))
    for i in range(n): 
        random_index= random.randint(0,len(U4)-1)
        i = U4[random_index]
        print
        if (i[0][1] != i[1][1] and i[0][1] != i[2][1]  and i[0][1]!= i[3][1] 
            and i[1][1] != i[2][1]  and i[1][1]!= i[3][1]
            and i[2][1] != i[3][1]):
            count+=1
            # print(i)
    print("3b) ", count)
    return float(count/n)    

print("3b) ", Ex3b(100))

def Ex3c (n):
    count = 0
    Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
    Suits = {'♡', '♢', '♣', '♠'}
    Cards = list(itertools.product(Ranks, Suits))
    U4 = list(itertools.combinations(Cards, 4))
    for i in range(n): 
        random_index= random.randint(0,len(U4)-1)
        i = U4[random_index]
        if(checkSameColor(i)):
            count += 1
            # print(i)
    print("3c) ", count)   
    return count/n

print("3c) ", Ex3c(100))

def Ex3d (n):
    count = 0
    Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
    Suits = {'♡', '♢', '♣', '♠'}
    Cards = list(itertools.product(Ranks, Suits))
    U4 = list(itertools.combinations(Cards, 4))
    for i in range(n): 
        random_index= random.randint(0,len(U4)-1)
        i = U4[random_index]
        if(checkSameValue(i)):
            count+= 1
            # print(i)
    print("3d) ", count)
    return float(count/n)    
print("3d) ", Ex3d(100000))

def Ex3e (n):
    count = 0
    Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
    Suits = {'♡', '♢', '♣', '♠'}
    Cards = list(itertools.product(Ranks, Suits))
    U4 = list(itertools.combinations(Cards, 4))
    for i in range(n): 
        random_index= random.randint(0,len(U4)-1)
        i = U4[random_index]
        if(checkNumber(i)):
            count+= 1
            # print(i)
    print("3e) ", count)
    return float(count/n)    
print("3e) ", Ex3e(10))


def Ex3f (n):
    count = 0
    Ranks = {1,2,3,4,5,6,7,8,9,10,'J','Q','K'}
    Suits = {'♡', '♢', '♣', '♠'}
    Cards = list(itertools.product(Ranks, Suits))
    U4 = list(itertools.combinations(Cards, 4))
    for i in range(n): 
        random_index= random.randint(0,len(U4)-1)
        i = U4[random_index]
        if checkFace(i):
            count+= 1
            # print(i)
    print("3f) ", count)
    return float(count/n)    
print("3f) ", Ex3f(1000))

