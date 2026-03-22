s1 = input(); s2 = input()
c = 0
used = ""
for ch in s1:
    if ch in s2 and ch not in used:
        c += 1
        used += ch
print(c)