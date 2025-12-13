
import math
import matplotlib.pyplot as plt


def pmf_poisson(k , lam):
    return (math.pow(lam,k) * math.pow(math.e,-1*lam))/(math.factorial(k))

def plot_pmf_poisson(n, lam):
    K = list(range(0, n + 1 ))
    P_poission = [pmf_poisson(k,lam) for k in K]
    plt.plot(K, P_poission, '-o')
    plt.title('PMF of Poisson(%i)' %lam)
    plt.xlabel('Number of Events')
    plt.ylabel('Probality of Number Events')
    plt.show()
    
# plot_pmf_poisson(25,5)


def ex1():
    print('1a: ')
    print(pmf_poisson(2,3))
    print('1b: ')
    plot_pmf_poisson(5,3)
    
ex1()

def ex2():
    print('2a: ')
    print(pmf_poisson(3,2))
    print('2b: ')
    plot_pmf_poisson(5,2)
    
ex2()

def ex3():
    print('3a: ')
    print(pmf_poisson(2,0.5*3))

ex3()