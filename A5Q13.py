s = input()

mx = 0
ans = ""

for ch in s:
    c = 0

    # count frequency manually
    for x in s:
        if x == ch:
            c += 1

    # update maximum
    if c > mx:
        mx = c
        ans = ch

print(ans)