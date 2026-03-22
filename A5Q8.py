s = input()

a = False
d = False

for ch in s:
    if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z':
        a = True
    if '0' <= ch <= '9':
        d = True

print(a and d)