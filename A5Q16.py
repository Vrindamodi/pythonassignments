s = input()

for d in "0123456789":
    count = 0

    for ch in s:
        if ch == d:
            count += 1

    if count > 0:
        print(d, ":", count)

OR TO PRINT TOTAL FREQ

s = input()

total = 0

for ch in s:
    if '0' <= ch <= '9':
        total += 1

print("Total digits =", total)