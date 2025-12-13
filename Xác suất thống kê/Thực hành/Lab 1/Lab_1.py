import itertools
# Ex 1: Chinh hop - Permutation
print("Ex 1:")
A = {1,2,3,4,5}
num_3_digit = list(itertools.permutations(A,3)) 
print(num_3_digit)
print(len(num_3_digit))

# Example 
def cross(A,B):
    '''The set of ways of concatenating one item from
collection A with one from B.'''
    return {a+b for a in A for b in B}

# Ex 2: 
print("Ex 2:")
urn_2 = cross('W','12345678') | cross('B','123456') | cross ('R','123456789')
#Find a list of all possible 3 balls and assign to variable U3. Assign number
#of set U3 to variable len_U3.
U3 = list(itertools.combinations(urn_2, 3))
print("a: ")
for s in U3:
    print(s)
print(len(U3))

# Enumerate all possible cases of three balls of different colors.
print("b: ")
for s in U3:
    if (s[0][0] != s[1][0] and s[1][0] != s[2][0] and s[2][0] != s[0][0]):
        print (s)

# Enumerate all possible cases of the first ball being white and the second
#ball red.
print("c: ")
for s in U3:
    if s[0][0] == 'W' and s[1][0] == 'R':
        print(s)

# Ex 3: 
# Number of books in each subject
print("Ex 3:")
math_count = 4
physics_count = 3
chemistry_count = 2
language_count = 1

# Generate all possible permutations within each subject group
math_arrangements = list(itertools.permutations(range(1, math_count+1)))
physics_arrangements = list(itertools.permutations(range(1, physics_count+1)))
chemistry_arrangements = list(itertools.permutations(range(1, chemistry_count+1)))
language_arrangements = list(itertools.permutations(range(1, language_count+1)))

# Print the arrangements within each subject
for math_perm in math_arrangements:
    for physics_perm in physics_arrangements:
        for chemistry_perm in chemistry_arrangements:
            for language_perm in language_arrangements:
                arrangement = ['Math ' + str(num) for num in math_perm]
                arrangement += ['Physics ' + str(num) for num in physics_perm]
                arrangement += ['Chemistry ' + str(num) for num in chemistry_perm]
                arrangement += ['Language ' + str(num) for num in language_perm]
                print(arrangement)


# Ex 4:
print("Ex 4:")
men = cross('M','123456') 
women = cross ('W','123456789')

# Generate all possible combinations of 3 men and 2 women
men_combinations = itertools.combinations(men, 3)
women_combinations = itertools.combinations(women, 2)

product_combinations = itertools.product(men_combinations, women_combinations)

total_combinations = 0

for x in product_combinations:
    total_combinations +=1
    men_selection = ', '.join(x[0])
    women_selection = ', '.join(x[1])
    print(f"{total_combinations}: {men_selection}, {women_selection}")

# Print the total number of combinations
print("\nTotal number of different selections:", total_combinations)


# Ex 5:
print("Ex 5:")
ranks = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
suits = ['♠', '♦', '♣', '♥']
suits_forprint = ['Spades' , 'Diamonds' , 'Clubs' ,'Hearts']
deck = cross(ranks, suits)
poker_5 = list(itertools.combinations(deck, 5))
deck_print = cross(ranks, suits_forprint)
poker_5_for_print = list(itertools.combinations(deck_print, 5))
for tmp in poker_5_for_print:
    print(tmp)
len_poker_5 = len(poker_5)

three_of_a_kind = []

for hand in poker_5:
    rank_counts = {}
    for card in hand:
        rank = card[:-1]  # Extract the rank part of the card (e.g., 'A' from 'AS')
        rank_counts[rank] = rank_counts.get(rank, 0) + 1

    # Check if there are exactly 2 unique ranks and one of them has a count of 3
    if len(rank_counts) == 2 and 3 in rank_counts.values():
        three_of_a_kind.append(hand)

len_three_of_a_kind = len(three_of_a_kind)

# Print the results
print("Total number of 5-card poker hands:", len_poker_5)
print("Total number of 'three of a kind' hands:", len_three_of_a_kind)




