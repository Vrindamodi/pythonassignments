import difflib

# Take list input from user
n = int(input("Enter number of words: "))
words = []

for i in range(n):
    word = input(f"Enter word {i+1}: ")
    words.append(word)

# Take target string
target = input("Enter target string: ")

# Find close matches
matches = difflib.get_close_matches(target, words, n=10, cutoff=0.5)

# Output
print("\nClose matches:")
if matches:
    for match in matches:
        print(match)
else:
    print("No close matches found")


# B) (target = input("Enter string: ")

words = ["cat", "bat", "rat", "cut", "cast", "at"]
target = input("Enter string: ")

result = []

for w in words:
    
    # check same length
    len1 = 0
    for _ in w:
        len1 += 1

    len2 = 0
    for _ in target:
        len2 += 1

    if len1 != len2:
        continue

    # count differences
    diff = 0
    i = 0
    while i < len1:
        if w[i] != target[i]:
            diff += 1
        i += 1

    if diff == 1:
        result.append(w)

print("Close matches:", result)