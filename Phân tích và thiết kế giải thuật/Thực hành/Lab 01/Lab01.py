import sympy as sp

def compare_growth(functions, labels):
    n = sp.symbols("n")
    growth_comparisons = []

    for i in range(len(functions)):
        for j in range(len(functions)):
            if i != j:
                limit = sp.limit(functions[i] / functions[j], n, sp.oo)
                if limit == sp.oo:
                    growth_comparisons.append((labels[i], labels[j]))

    print_growth_comparisons(growth_comparisons)
    print_sorted_functions(functions, n)

def print_growth_comparisons(growth_comparisons):
    print("Growth comparisons (function grows faster):")
    for comparison in growth_comparisons:
        print(f"{comparison[0]} grows faster than {comparison[1]}")

def print_sorted_functions(functions, n):
    sorted_functions = sorted(functions, key=lambda f: sp.limit(f / n, n, sp.oo))
    print("\nAscending order of growth:")
    for func in sorted_functions:
        print(func)


n = sp.symbols("n")

#Ex 4
f1 = n**2.5
f2 = sp.sqrt(2*n)
f3 = n + 10
f4 = 10**n
f5 = 100**n
f6 = n**2 * sp.log(n)
functions_f = [f1, f2, f3, f4, f5, f6]
labels_f = ['f1', 'f2', 'f3', 'f4', 'f5', 'f6']


#Ex 5
g1 = 2**(sp.log(n))
g2 = 2**n
g3 = n**(4/3)
g4 = n * (sp.log(n)**3)
g5 = n**sp.log(n)
g6 = 2**(2**n)
g7 = 2**(n**2)
functions_g = [g1, g2, g3, g4, g5, g6, g7]
labels_g = ['g1', 'g2', 'g3', 'g4', 'g5', 'g6', 'g7']

# Call the function
print("Ex 4: ")
compare_growth(functions_f, labels_f)
print("\nEx 5: ")
compare_growth(functions_g, labels_g)