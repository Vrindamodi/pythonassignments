# Input
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

# Extract words from s1
words1 = []
word = ""

for ch in s1 + " ":
    if ch != " ":
        word += ch
    else:
        if word != "":
            words1.append(word)
            word = ""

# Extract words from s2
words2 = []
word = ""

for ch in s2 + " ":
    if ch != " ":
        word += ch
    else:
        if word != "":
            words2.append(word)
            word = ""

# Find uncommon words
print("Uncommon words:")

# Words in s1 but not in s2
for w1 in words1:
    found = False
    for w2 in words2:
        if w1 == w2:
            found = True
            break
    if not found:
        print(w1)

# Words in s2 but not in s1
for w2 in words2:
    found = False
    for w1 in words1:
        if w2 == w1:
            found = True
            break
    if not found:
        print(w2)