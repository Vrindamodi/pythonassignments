s = input("Enter string: ")
k = int(input("Enter rotation value: "))

k = k % len(s)   # handles large k

rotated = s[k:] + s[:k]

print("Rotated string:", rotated)
Or

s = input("Enter string: ")
k = int(input("Enter rotation value: "))

# Manually find length (no len())
n = 0
for _ in s:
    n += 1

k = k % n

rotated = ""

# Append characters from k to end
i = k
while i < n:
    rotated += s[i]
    i += 1

# Append characters from start to k
i = 0
while i < k:
    rotated += s[i]
    i += 1

print("Rotated string:", rotated)
