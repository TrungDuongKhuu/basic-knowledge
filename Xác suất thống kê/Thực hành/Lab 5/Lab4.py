import random
import numpy as np
import math
#Ex 1

x = np.random.choice([0,1,2,3,4,5], 3650, p = [0.1, 0.2, 0.3, 0.2, 0.15, 0.05])

# (a) Determine the values ​​of the random variable X and store it in variable X.
print("Ex 1a: ")
X = set(x)
print(X)

# (b) Calculate the probability distribution function of the random variable X and store it in variable P (list type).
print("Ex 1b: ")
x = np.ndarray.tolist(x)
P = [x.count(i)/len(x) for i in X]
print(P)

# (c) Calculate the characteristic parameters of random variable X including: expectation, variance, standard deviation.
print("Ex 1c: ")
# -- Expectation - Ky vong
print("Expectation: ")
EX = 0
for x in X:
    EX = EX + (x*P[x-1])
print(EX)
# -- Variance - Phuong sai 
print("Variance: ")
VarX = 0
for i in X:
    VarX = VarX + (i-EX)*(i-EX)*P[i-1]
print(VarX)
# -- Standard deviation - Do lech chuan
print("Standard deviation: ")
SD = math.sqrt(VarX)
print(SD)

# (d) Calculate the probability of having 3 or more emergency cases.
print("Ex 1d: ")
print(P)
FX = sum(P[3:])
print(FX)

#Ex 2 
coins = np.random.choice([0,1,2], 10000)
# (a) Save the results of flipping 2 coins into the variable x (list type). For example, x = [0, 2, 1] represents 3 times of launching, the first time no coin has a head, the second time both of them have a head, the third time has only one head.
print("Ex 2a: ")
x = np.ndarray.tolist(coins)
print(x)
# (b) Find the values ​​of random variable X and save to variable X.
print("Ex 2b: ")
X = set(x)
print(X)
# (c) Calculate the probability distribution function of the random variable X and store it in variable P (list type).
print("Ex 2c: ")
P = [x.count(i)/len(x) for i in X]
print(P)
# (d) Calculate the characteristic parameters of random variable X including: expectation, variance, standard deviation.
print("Ex 2d: ")
# -- Expectation - Ky vong
print("Expectation: ")
EX = 0
for i in X:
    EX = EX + (i*P[i-1])
print(EX)
# -- Variance - Phuong sai 
print("Variance: ")
VarX = 0
for i in X:
    VarX = VarX + (i-EX)*(i-EX)*P[i-1]
print(VarX)
# -- Standard deviation - Do lech chuan
print("Standard deviation: ")
SD = math.sqrt(VarX)
print(SD)
# (e) Calculate the probability to have at least one head.
print("Ex 2e: ")
FX = sum(P[1:])
print(FX)
