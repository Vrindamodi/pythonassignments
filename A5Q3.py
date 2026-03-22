s = input('enter')
i = int(input('enter index'))

# manual length
n = 0
for _ in s:
    n += 1

res = ""
idx = 0

while idx < n:
    if idx != i:
        res += s[idx]
    idx += 1

print(res)