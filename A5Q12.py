s = input()

# Step 1: calculate length manually
length = 0
for ch in s:
    length += 1

mIN = length
ans = ""

# Step 2: find least frequent character
for ch in s:
    c = 0
    for x in s:
        if x == ch:
            c += 1

    if c < mIN:
        mIN = c
        ans = ch

print(ans)


FOR all

s = input()

# Step 1: manual length
length = 0
for ch in s:
    length += 1

# Step 2: find minimum frequency
mn = length

for ch in s:
    c = 0
    for x in s:
        if x == ch:
            c += 1
    if c < mn:
        mn = c

# Step 3: print all characters with that frequency (no duplicates)
printed = ""

for ch in s:
    if ch not in printed:
        c = 0
        for x in s:
            if x == ch:
                c += 1

        if c == mn:
            print(ch, end=" ")
            printed += ch