import itertools
import random
from fractions import Fraction
def P(event , space):
     return Fraction(len(event & space), len(space))

# Ranks = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K'}
# Suits = {'♡', '♢', '♣', '♠'}
# Cards = list(itertools.product(Ranks , Suits))

# # Generate all possible combinations of 3 cards from the deck
# all_combinations = list(itertools.combinations(Cards, 3))
# all_combinations = set(all_combinations)
# print(len(all_combinations))
# # for i in all_combinations:
# #     print(i)
# # A1 = []
# # for combination in all_combinations:
# #     count_K = sum(1 for card in combination if 'K' in card)
# #     if count_K == 1 or count_K == 2:
# #         A1.append(combination)
# # print("Combinations with 1 or 2 'K' cards:")
# # # for combination in A1:
# # #     print(combination)
# # print(len(A1))

# A2 = []
# for combination in all_combinations:
#     count_K = sum(1 for card in combination if 'K' in card)
#     if count_K == 1 or count_K == 2 or count_K == 3:
#         A2.append(combination)
# print("Combinations at least 1 'K' cards:")
# print(len(A2))
# # for card in A2:
# #     print(card)

# A2 = set(A2)
# P_A2 = P(A2, all_combinations)
# print(float(P_A2))

import random
import itertools



# Define the genders (M for Male and F for Female)
genders = ['M', 'F']

# Generate all possible combinations of 3 males (M) and 3 females (F)
combinations = list(itertools.combinations(genders * 3, 3))

# Convert each combination to a string
combination_strings = [''.join(combination) for combination in combinations]

# Remove duplicates by converting to a set and back to a list
unique_combination_strings = list(set(combination_strings))

# Print the unique combinations
print(unique_combination_strings)



