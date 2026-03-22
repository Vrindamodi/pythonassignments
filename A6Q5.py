words = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}  # key: tuple of letter counts, value: list of words

for word in words:
    # build count of letters
    count = [0] * 26
    for ch in word:
        index = ord(ch) - ord('a')
        count[index] += 1
    key = tuple(count)  # tuples can be dictionary keys

    if key in groups:
        groups[key] += [word]
    else:
        groups[key] = [word]

# convert dict to list of lists
result = list(groups.values())
print(result)