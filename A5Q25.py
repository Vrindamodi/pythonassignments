from itertools import permutations

s = input("Enter a string: ")

p = permutations(s)

for tup in p:
    for ch in tup:
        print(ch, end="")
    print()   # new line after each permutation