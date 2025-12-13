#Ex 1
print("Excercise 1:")
print(15*2+7*8)
print(20-15+15*2)
print(20+30-3*15+5*5**2)
print((4/6+2/6)/(5/2+1/2))
print((14/2)+7)
print((5*2)/(5-20*3**2+30))

#Ex 2
print("Excercise 2:")
print('15*2+7*8 =',str(15*2+7*8))
print('20-15+15*2 =',str(20-15+15*2))
print('20+30-3*15+5*5**2 =',str(20+30-3*15+5*5**2))
print('(4/6+2/6)/(5/2+1/2) =',str((4/6+2/6)/(5/2+1/2)))
print('(14/2)+7 =',str((14/2)+7))
print('(5*2)/(5-20*3**2+30) =',str((5*2)/(5-20*3**2+30)))

# Ex 3
print("Excercise 3:")
def sumN(n):
    sum = 0
    if(n >= 0):
        for i in range(n+1):
            sum = sum + i
    else:
        for i in range(n,0):
            sum = sum + i
    return sum

print(sumN(-5))

#Ex 4
print("Excercise 4:")
def removeSpace(string):
    result = string.split()
    result = "".join(result)
    return result

def replaceSpace(string):
    result = string.split()
    result = "_".join(result)
    return result

print(removeSpace("Hello Duong"))
print(replaceSpace("Hello Duong"))

# Ex 5
print("Excercise 5:")
def Operation (string):
    if '+' in string:
        return '+'
    if '-' in string:
        return '-'
    if '**' in string:
        return '**'
    if '*' in string:
        return '*'
    if '/' in string:
        return '/'
    if '%' in string:
        return '%'
    return ""

def calTwoNumber(string):
    number = string.split(Operation(string))
    if(Operation(string)=='+'):
        result = int(number[0])+int(number[1])
    if(Operation(string)=='-'):
        result = int(number[0])-int(number[1])
    if(Operation(string)=='*'):
        result = int(number[0])*int(number[1])
    if(Operation(string)=='/'):
        result = int(number[0])/int(number[1])
    if(Operation(string)=='%'):
        result = int(number[0])%int(number[1])
    if(Operation(string)=='**'):
        result = int(number[0])**int(number[1])
    return result

print(calTwoNumber("23**12"))

# Ex 6 
print("Excercise 6:")
def calTwoNumberUseDic(string):
    number = string.split(Operation(string))
        
    operations_functions = {
            '+': int(number[0])+int(number[1]),
            '-': int(number[0])-int(number[1]),
            '*': int(number[0])*int(number[1]),
            '/': int(number[0])/int(number[1]),
            '%': int(number[0])%int(number[1]),
            '**': int(number[0])**int(number[1])
        }

    return operations_functions[Operation(string)]
print(calTwoNumberUseDic("23**12"))

# Ex 7
print("Excercise 7:")
def mSum(A,B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        print("Matrix dimension error")
        return None
    result = [[A[i][j] + B[i][j]  for j in range(len(A[0]))] for i in range(len(A))]
    print(result)
X = [[12,7,3],
    [4 ,5,6],
    [7 ,8,9]]
 
Y = [[5,8,1],
    [6,7,3],
    [4,5,9]]
mSum(X,Y)    
# Ex 8
print("Excercise 8:")
def mProd(A,B):
    if len(A) != len(B[0]) or len(A[0]) != len(B):
        print("Matrix dimension error")
        return None

    result = [[0 for x in range(len(A))] for y in range(len(B[0]))] 
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    print(result)



mProd(X,Y)

#Ex 9
print("Excercise 9:")
def splitSubject(string):
    Sub = ["I", "We", "You", "They", "He", "She", "It", "i", "we", "you", "they", "he", "she", "it"]
    temp = []
    for sub in Sub:
        if sub in string:
            temp = string.split()
    return temp

def ithCombine(p,q):
    print("if "+p+", then "+q)

def panqCombine(p,q):
    temp = splitSubject(q)
    print(p+", and " +temp[0]+" not "+ " ".join(temp[1:]))

def npoqCombine(p,q):
    temp = splitSubject(p)
    print(temp[0]+" not "+ " ".join(temp[1:])+ ", or " +q)

p= "it sunny" 
q= "I go camping"

ithCombine(p,q)
panqCombine(p,q)
npoqCombine(p,q)