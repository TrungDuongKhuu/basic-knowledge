import sympy
import math
import numpy as np
from primePy import primes
#Ex 1
print("Ex 1: ")
def nextPrime(n):
    return sympy.nextprime(n)
print(nextPrime(3))

#Ex 2
print("Ex 2: ")
def primeFact(p):
  return primes.factors(p)

def primeCount(p):
  lst = primeFact(p)
  temp = 0
  result = []
  for x in lst:
    if temp == x:
      continue
    result.append(lst.count(x))
    temp = x
  return result
print(primeFact(60))
print(primeCount(60))

#Ex 3
print("Ex 3: ")
def printPrime(n):
  result = []
  for x in range(0, n+1):
    if sympy.isprime(x):
      result.append(x)
  return result
print(printPrime(60))

#Ex 4
print("Ex 4: ")
def helpOdyssey(n):
  if n < 2:
    return []
  else:
    O = [2]
    i  = 3
    flag = True
    j = 0
    while True:
        if j + 1 <= len(O):
          if i%O[j]==0:
            flag = True

          if i + 2 < n:
            i+=2
            flag = True
          else:
            return O

          if flag == True:
            O.append(i)
          j += 1
        else:
          break

print(helpOdyssey(10))
print(helpOdyssey(25))
print(helpOdyssey(5))

#Ex 5
print("Ex 5: ")
def gcd(a,b):
  return math.gcd(a,b)
print(gcd(10,25))

#Ex 6
print("Ex 6: ")
def lcm(a,b):
  return abs(a*b) // math.gcd(a, b)
print(lcm(10,25))
print(gcd(10,25)*lcm(10,25))

#Ex 7
print("Ex 7: ")
def dec2bin(number):
  return bin(number).replace("0b", "")
print(dec2bin(5))

#Ex 8 
print("Ex 8: ")
def decfloat2bin(decimal_num):
    integer_part = int(decimal_num)
    fractional_part = decimal_num - integer_part

    binary_integer = bin(integer_part)[2:]

    binary_fractional = ''
    precision= 2
    while precision > 0:
        fractional_part *= 2
        bit = int(fractional_part)
        binary_fractional += str(bit)
        fractional_part -= bit
        precision -= 1

    binary_result = binary_integer + '.' + binary_fractional

    return binary_result

print(decfloat2bin(5.25))


#Ex 9
print("Ex 9: ")
def dec2hex(decimal_num):
    return hex(decimal_num).replace("0x", "")
print(dec2hex(111))

#Ex 10
print("Ex 10: ")
def convertbase(a, base1, base2):
  if base1 == 10 and base2 == 2: 
    return decfloat2bin(a)
  if base1 == 10 and base2 == 8: 
    return oct(a).replace("0o", "")
  if base1 == 10 and base2 == 16: 
    number = dec2hex(a)
    number = number.replace('a', ',10').replace('b', ',11').replace('c', ',12').replace('d', ',13').replace('e', ',14').replace('f', ',15')
    return number

  if base1 == 2 and base2 == 10:
    return int(str(a), 2)
  if base1 == 2 and base2 == 8:
    return oct(int(str(a), 2)).replace("0o", "")
  if base1 == 2 and base2 == 16:
    return hex(int(str(a), 2)).replace("0x", "").upper()
  if base1 == 8 and base2 == 2:
    return bin(int(str(a), 8))[2:]

  if base1 == 8 and base2 == 10:
    return int(str(a), 8)
  if base1 == 8 and base2 == 16:
    return hex(int(str(a), 8)).replace("0x", "").upper()
  if base1 == 16 and base2 == 10:
    return int(str(a), 16)
  if base1 == 16 and base2 == 2:
    return bin(int(str(a), 16))[2:]
  if base1 == 16 and base2 == 8:
    return oct(int(str(a), 16)).replace("0o", "")
  return None

print(convertbase(100,2,10))
    
