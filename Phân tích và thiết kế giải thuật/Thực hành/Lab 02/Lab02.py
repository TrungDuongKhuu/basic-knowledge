import math

def master_theorem(a, b, fn):
    if isinstance(fn, str) and 'n' in fn:
        k = int(fn.split('^')[-1]) if '^' in fn else 1
    elif isinstance(fn, (int, float)):
        k = 0
    else:
        k = 1  

    if a > b ** k:
        return f"T(n) = Θ(n^{math.log(a, b)})"
    elif a == b ** k:
        return f"T(n) = Θ(n^{k} log(n))"
    else:
        return f"T(n) = Θ(n^{k})"

a = master_theorem(1, 2, "1000")
b = master_theorem(3, 2, "n")
c = master_theorem(2, 2, 1)
d = master_theorem(4, 2, "n")
e = master_theorem(9, 3, "n")
g = master_theorem(3, 4, "n**n")
h = master_theorem(3, 3, "sqrt(n)")
i = master_theorem(3, 3, "n**2.5")
j = master_theorem(3, 3, "n**3")
k = master_theorem(3, 3, "5**3")
l = master_theorem(3, 3, "n**2")

print(a)
print(b)
print(c)
print(d)
print(e)
print(g)
print(h)
print(i)
print(j)
print(k)
print(l)