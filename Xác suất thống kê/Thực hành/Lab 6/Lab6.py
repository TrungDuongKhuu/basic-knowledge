import matplotlib.pyplot as plt
import math
import itertools


def pmf_bernoulli (p,x):
    P =  pow(p,x) *pow((1-p),(1-x))
    return P

def plot_pmf_beroulli (p):
    X = [0,1]
    P_bernoulli = [pmf_bernoulli(p,x) for x in X]
    plt.plot(X, P_bernoulli, 'o')

    plt.title('PMF of Bernoulli (p = %.2f)' %(p))
    plt.xlabel('Value')
    plt.ylabel('Probability')
    plt.show()

# plot_pmf_beroulli(0.5)


def pmf_binom(k,n,p):
    P = math.comb(n,k)  * pow(p,k) * pow((1-p),(n-k))
    return P

def plot_pmf_binom (n, p):
    K = list(range(0,n+1))
    P_binom = [pmf_binom(k,n,p) for k in K]
    plt.plot(K, P_binom, '-o')
    axes = plt.gca()
    axes.set_xlim([0,n])
    axes.set_ylim([0,1.1 * max(P_binom)])
    plt.title('PMF of Bin(%i, %.2f)' %(n,p))
    plt.xlabel('Number k of successes')
    plt.ylabel('Probability of k successes')
    plt.show()

# plot_pmf_binom(15, 0.5)

def ex1():
    print('1a:', pmf_binom (4,10,0.3))
    print('1b:')
    plot_pmf_binom(10, 0.3)

ex1()

def ex2():
    print('2a:', pmf_binom (2,5,0.1))
    print('2b:')
    plot_pmf_binom(5, 0.1)

ex2()

def ex3():
    print('3a:', pmf_binom (90,100,0.95))
    print('3b:')
    plot_pmf_binom(10, 0.95)

ex3()
