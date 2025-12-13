import timeit
from random import shuffle
# Example
def mergesort(A, i, j):
    if i == j: return None
    k = (i + j)//2
    mergesort(A,i,k)
    mergesort(A,k+1,j)
    merge(A, i, k, j)

def merge(A,i,k,j):
    B = [0 for _ in range(len(A))]
    p1, p2, p3 = i, k+1, i
    while p1 <= k and p2 <= j:
        if A[p1] < A[p2]:
            B[p3] = A[p1]
            p1 += 1
        else:
            B[p3] = A[p2]
            p2 += 1
        p3 += 1
    while p1 <= k:
        B[p3] = A[p1]
        p3 += 1
        p1 += 1
    while p2 <= j:
        B[p3] = A[p2]
        p3 += 1
        p2 += 1
    for r in range(i, j+1):
        A[r] = B[r]

#T(n) = 2T(2n/2)+ O(n)
#Time Complexity: O(nlogn)
#Space Complexity: O(n)
        
print("Example: ")
x = list(range(100))
shuffle(x)
print("Shuffle list: \n", x)
start = timeit.default_timer()
mergesort(x,0, len(x) - 1)
stop = timeit.default_timer()
print("Mergesort list: \n",x)
print('Time: ', stop - start)

# Excercise 1
def binary_search(arr, target):

    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2  

        if arr[mid] == target:
            return mid  
        elif arr[mid] < target:
            left = mid + 1  
        else:
            right = mid - 1  

    return -1 
    
#T(n) = T(n/2)+ O(1)
#Time Complexity: O(logn)
#Space Complexity: O(1)

print("Exercise 1: ")
x = list(range(100))
shuffle(x)
start = timeit.default_timer()
binary_search(x, 56)
stop = timeit.default_timer()
print(x)
print('Time: ', stop - start)

# Excercise 2
def partition(arr, low, high):

    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)
    
    swap(arr, i + 1, high)
    return i + 1

def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

def quickSort(arr, low, high):
    if low < high:
        
        pi = partition(arr, low, high)
        
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)

# T(n) = 2T(n/2)+ O(n)
# Best and Average Case Time Complexity: O(nlogn)
# Worst Case Time Complexity: O(n^2)
# Average Case Space Complexity: O(logn)
# Worst Case Space Complexity: O(n)
    
print("Exercise 2: ")
x = list(range(100))
shuffle(x)
print("Shuffle list: \n", x)
start = timeit.default_timer()
quickSort(x,0, len(x) - 1)
stop = timeit.default_timer()
print("Mergesort list: \n",x)
print('Time: ', stop - start)
