s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

# Manually find lengths
n1 = 0
for _ in s1: n1 += 1
n2 = 0
for _ in s2: n2 += 1

# Pointers
i = 0          # pointer for s1
j = n2 - 1     # pointer for s2
result = ""

# Take characters alternately
while i < n1 and j >= 0:
    result += s1[i]   # s1 forward
    result += s2[j]   # s2 backward
    i += 1
    j -= 1

# Append leftover from s1
while i < n1:
    result += s1[i]
    i += 1

# Append leftover from s2 in reversed order
while j >= 0:
    result += s2[j]
    j -= 1

print("Resulting string:", result)

OR

s1 = input()
s2 = input()

result = ""
n = len(s1)
m = len(s2)

min_len = n if n < m else m

# alternating characters
for i in range(min_len):
    result += s1[i]
    result += s2[m - 1 - i]

# leftover from s1 (normal order)
for i in range(min_len, n):
    result += s1[i]

# leftover from s2 (reverse order)
for i in range(m - min_len - 1, -1, -1):
    result += s2[i]

print(result)
