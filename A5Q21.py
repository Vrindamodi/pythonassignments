s = input()

words = []
word = ""

# manual split
for ch in s + " ":
    if ch != " ":
        word += ch
    else:
        words += [word]
        word = ""

# manual join
res = ""
i = 0
for w in words:
    res += w
    if i < len(words) - 1: // to ensure there is no space at the end
        res += " "
    i += 1

print(res)